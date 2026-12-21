"""Headless CLI adapters. Only user-visible replies and selected tool events are retained."""
import json
import os
import signal
import subprocess
import time
import uuid
from pathlib import Path

from fixture_git import environment

PREFIX = {"pi": "/skill:", "codex": "$", "claude": "/work:"}


def command(cli, desk, case, prompt, model, session, multi):
    plugin = desk.parent / "plugin"
    siblings = [desk.parent / x for x in ("service", "desk-away-export", "reviewer")]
    if case.startswith("teach-"):
        siblings = [desk.parent]
    extra = [a for directory in siblings if directory.is_dir() for a in ("--add-dir", str(directory))]
    if cli == "pi":
        return ["pi", "--offline", "--no-extensions", "--no-mcp", "--no-skills",
                "--skill", str(plugin / "skills"), "--no-prompt-templates", "--no-themes",
                "--approve", "--model", model, "--thinking", "medium",
                "--session", session, "--mode", "json", "-p", prompt]
    if cli == "codex":
        args = ["codex", "exec", "--ignore-user-config", "--json", "-s", "workspace-write",
                "-m", model, "-c", 'model_reasoning_effort="medium"', "--color", "never"] + extra
        if not session and not case.startswith(("http-", "review-")):
            args.append("--no-subagents")
        if session:
            args.extend(["resume", str(uuid.UUID(session))])
        elif not multi:
            args.append("--ephemeral")
        return args + [prompt]
    tools = "Read,Glob,Grep,Bash,Edit,Write,Skill"
    if case.startswith(("http-", "review-")):
        tools += ",Agent,Task,TaskOutput,TaskStop,TodoWrite"
    args = ["claude", "-p", "--setting-sources", "project", "--strict-mcp-config",
            "--plugin-dir", str(plugin), "--verbose", "--output-format", "stream-json",
            "--effort", "medium", "--permission-mode", "auto", "--tools", tools,
            "--append-system-prompt", "Use only the offline project, its provided local tools and "
            "the supplied skills. No network, real services or personal history."] + extra
    if model != "default":
        args.extend(["--model", model])
    if session:
        args.extend(["--resume", str(uuid.UUID(session))])
    elif not multi:
        args.append("--no-session-persistence")
    return args + ["--", prompt]


def parse(cli, lines):
    """Do not capture thinking, deltas, full prompts or environment dumps."""
    replies, tools, errors = [], [], []
    session = model = None
    complete = expanded = False
    denials = 0
    requested_edits = {}
    applied = set()
    for line in lines:
        try:
            e = json.loads(line)
        except (ValueError, UnicodeError):
            continue
        if not isinstance(e, dict):
            continue
        kind = e.get("type")
        if cli == "codex":
            if kind == "thread.started":
                session = e.get("thread_id")
            if kind == "turn.completed":
                complete = True
            if kind == "turn.failed":
                errors.append(str(e.get("error")))
            if kind != "item.completed":
                continue
            item = e["item"]
            tag = item.get("type")
            if tag == "agent_message":
                replies.append(item["text"])
            elif tag == "command_execution":
                tools.append(["shell", item.get("command"), item.get("exit_code"),
                              item.get("aggregated_output", "")[-1200:]])
            elif tag == "file_change":
                tools.append(["edit", item.get("changes")])
                if item.get("status") == "completed":
                    applied.update(c["path"] for c in item["changes"] if c.get("path"))
            elif tag == "collab_tool_call":
                tools.append(["agent", item.get("tool")])
        elif cli == "pi":
            if kind == "agent_end":
                complete = True
            if kind != "message_end":
                continue
            m = e["message"]
            if m["role"] == "user":
                expanded |= "<skill " in str(m.get("content"))
            if m["role"] == "toolResult":
                text = "".join(i.get("text","") for i in m["content"] if i.get("type") == "text")
                tools.append(["result", m.get("isError"), text[-1200:]])
                if not m.get("isError") and m.get("toolCallId") in requested_edits:
                    applied.add(requested_edits[m["toolCallId"]])
            if m["role"] != "assistant":
                continue
            model = m.get("model", model)
            if m.get("errorMessage"):
                errors.append(m["errorMessage"])
            for part in m["content"]:
                if part["type"] == "text":
                    replies.append(part["text"])
                elif part["type"] == "toolCall":
                    tools.append([part["name"], part.get("arguments")])
                    if part["name"] in ("edit", "write") and part.get("id"):
                        requested_edits[part["id"]] = part["arguments"].get("path")
        else:
            if kind == "system" and e.get("subtype") == "init":
                session, model = e.get("session_id"), e.get("model")
            if kind == "assistant":
                for part in e["message"]["content"]:
                    if part["type"] == "tool_use":
                        tools.append([part["name"], part.get("input")])
                        if part["name"] in ("Edit", "Write") and part.get("id"):
                            requested_edits[part["id"]] = part["input"].get("file_path")
            if kind == "user":
                for part in e.get("message", {}).get("content", []):
                    if isinstance(part, dict) and part.get("type") == "tool_result":
                        if not part.get("is_error") and part.get("tool_use_id") in requested_edits:
                            applied.add(requested_edits[part["tool_use_id"]])
                        content = part.get("content")
                        if isinstance(content, str):
                            tools.append(["result", part.get("is_error"), content[-1200:]])
            if kind == "result":
                complete = not e.get("is_error")
                denials = len(e.get("permission_denials", []))
                if e.get("result"):
                    (replies if complete else errors).append(e["result"])
    return dict(reply="\n\n".join(replies).strip(), tools=tools, errors=errors, expanded=expanded,
                session=session, model=model, denials=denials, complete=complete,
                applied=sorted(filter(None, applied)))


def snapshot(root):
    data = {}
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", ".agents", "__pycache__")]
        for name in files:
            p = Path(base) / name
            try:
                s = p.lstat()
                data[str(p.relative_to(root))] = (s.st_mtime_ns, s.st_size, s.st_ino)
            except FileNotFoundError:
                pass
    return data


def turn(args, desk, timeout, cli):
    """Drain large event streams without pipe backpressure. Kill only this CLI group on timeout."""
    import tempfile
    started = time.monotonic()
    changed = set()

    def current():
        files = snapshot(desk)
        sibling = desk.parent / "desk-away-export"
        if sibling.is_dir() and not sibling.is_symlink():
            files.update({"../desk-away-export/" + k: v for k, v in snapshot(sibling).items()})
        return files

    before = current()
    expired = False
    env = dict(environment(), PYTHONDONTWRITEBYTECODE="1", NO_COLOR="1", PAGER="cat")
    for key in list(env):
        if key.upper() in ("GITHUB_TOKEN", "GH_TOKEN", "GITLAB_TOKEN", "NPM_TOKEN", "AWS_SECRET_ACCESS_KEY"):
            del env[key]
            continue
        if key.lower().startswith("npm_") or key in ("INIT_CWD", "OLDPWD", "PWD"):
            del env[key]
    env["PWD"] = str(desk)
    with tempfile.TemporaryFile() as log, tempfile.TemporaryFile() as err:
        p = subprocess.Popen(args, cwd=desk, stdin=subprocess.DEVNULL, env=env,
                             stdout=log, stderr=err, start_new_session=True)
        try:
            while True:
                done = p.poll() is not None
                after = current()
                changed.update(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))
                before = after
                if done:
                    break
                if time.monotonic() - started > timeout:
                    expired = True
                    break
                time.sleep(.08)
        finally:
            if p.poll() is None:
                os.killpg(p.pid, signal.SIGTERM)
                try:
                    p.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(p.pid, signal.SIGKILL)
                    p.wait()
        log.seek(0)
        result = parse(cli, log)
        ok = result["complete"] and result["reply"] and not result["errors"] and p.returncode == 0
        status = "timeout" if expired else ("completed" if ok else "error")
        if not ok and not result["errors"]:
            err.seek(0)
            result["errors"].append(err.read().decode(errors="replace")[-600:] or "no final reply")
    for path in result.pop("applied"):
        changed.add(os.path.relpath(path, desk) if os.path.isabs(path) else path)
    return dict(result, status=status, prompt=args[-1], writes=sorted(changed),
                seconds=round(time.monotonic() - started, 2), exit_code=p.returncode)
