"""Build reproducible local Git histories without personal settings or hooks."""
import os
import subprocess


def environment(author="Lab", email="lab@example.invalid"):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_ATTR_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0",
               GIT_AUTHOR_NAME=author, GIT_AUTHOR_EMAIL=email,
               GIT_COMMITTER_NAME=author, GIT_COMMITTER_EMAIL=email)
    return env


def git(dest, *args, date="2025-01-01T00:00:00Z", author="Lab", email="lab@example.invalid"):
    env = environment(author, email)
    env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    if args and args[0] == "diff":
        args = ("diff", "--no-ext-diff", "--no-textconv", *args[1:])
    return subprocess.check_output(
        ["git", "-c", "core.hooksPath=" + os.devnull, "-c", "commit.gpgsign=false",
         "-c", "core.fsmonitor=false", "-c", "core.attributesFile=" + os.devnull, *args],
        cwd=dest, env=env, text=True,
    ).strip()
