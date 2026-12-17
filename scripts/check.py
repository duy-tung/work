#!/usr/bin/env python3
"""Check the skill set against its own rules. Standard library only; Python 3.9 or later.

Usage: python3 scripts/check.py [repo root] [--base <git ref>]
Exits 1 when any check fails, and prints one line per failure with how to fix it.
With --base (a pull request's target branch), it also checks the release trail since that ref.
Each rule has a test in scripts/test_check.py that breaks a copy of the repo and sees it go red.
The real harness loaders are exercised separately by scripts/harness-check.mjs.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

if sys.version_info < (3, 9):
    sys.exit("scripts/check.py needs Python 3.9 or later")

ARGS = argparse.ArgumentParser(description="Check the skill set against its own rules.")
ARGS.add_argument("root", nargs="?", default=str(Path(__file__).resolve().parent.parent))
ARGS.add_argument("--base", help="git ref of the branch this change goes into; checks the release trail against it")
OPTS = ARGS.parse_args()
ROOT = Path(OPTS.root).resolve()
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
EM_DASH = "—"
MAX_SKILL_LINES = 150
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
# Files that several skills carry as copies of one source, so each skill works installed alone.
SHARED_COPIES = {
    "tracker-local.md": SKILLS / "setup" / "templates" / "tracker-local.md",
    "safe-break.md": SKILLS / "prove" / "references" / "safe-break.md",
}
LICENSE_HOLDERS = ("Pham Duy Tung", "Matt Pocock", "Lauren Tan")
# A model-invoked description sits in every session, so it stays a pointer (DECISIONS 37).
MAX_POINTER = 350
# The sections every docs/skills page has, in this order (write-skill/references/release.md).
DOC_SECTIONS = ("Nó làm gì", "Khi nào dùng", "Câu hỏi thường gặp", "Thấy nó chạy khi", "Nằm ở đâu")
# Letters only Vietnamese uses. Skills are written in English, docs for people in Vietnamese (DECISIONS 17).
VIETNAMESE_RE = re.compile(r"[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", re.I)
PEOPLE_DOCS = ("README.md", "CHANGELOG.md", "CREDITS.md", "docs", "eval-prompts")

LOAD_RE = re.compile(r"\b[Ll]oad the `([a-z0-9-]+)` skill\b")
MULTI_LOAD_RE = re.compile(r"\b[Ll]oad the `[a-z0-9-]+`(?: skill)?,? (?:and|or) (?:the )?`")
VERB_RE = re.compile(r"\b(?:[Ll]oad|[Cc]all|[Ii]nvoke|[Uu]se)\b[^.\n`]{0,30}`([a-z0-9-]+)`")
INLINE_LINK_RE = re.compile(
    r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*(<[^>]*>|[^)\s]+)(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)"
)
REF_DEF_RE = re.compile(r"^ {0,3}\[[^\]]+\]:\s*(<[^>]*>|\S+)", re.M)
SLUG_DROP_RE = re.compile(
    r"[ -⁯⸀-⹿\\'!\"#$%&()*+,./:;<=>?@\[\]^`{|}~¡-¿×÷]"
)

errors: list[str] = []


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def fail(where: Path, msg: str) -> None:
    errors.append(f"{rel(where)}: {msg}")


def md_files(base: Path) -> list[Path]:
    out = []
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        out += [Path(dirpath) / f for f in filenames if f.endswith(".md")]
    return sorted(out)


# YAML: only the flat subset these files use, read strictly. A value YAML would read
# differently from what it looks like (a quoted boolean, a plain value with ": " or " #")
# is an error, because the harnesses parse it with a real YAML parser.
def scalar(raw: str, where: Path, key: str) -> str | None:
    v = raw.strip()
    if v.startswith('"'):
        m = re.fullmatch(r'"((?:[^"\\]|\\.)*)"(?:\s+#.*)?', v)
        if not m:
            fail(where, f"{key}: malformed double-quoted value")
            return None
        return m.group(1).replace('\\"', '"').replace("\\\\", "\\")
    if v.startswith("'"):
        m = re.fullmatch(r"'((?:[^']|'')*)'(?:\s+#.*)?", v)
        if not m:
            fail(where, f"{key}: malformed single-quoted value")
            return None
        return m.group(1).replace("''", "'")
    if " #" in v:
        fail(where, f"{key}: ' #' starts a YAML comment and cuts the value; quote the value")
        return None
    if v[:1] in tuple("[]{}&*!|>%@`,#") or v in ("-", "?") or v[:2] in ("- ", "? "):
        fail(where, f"{key}: YAML does not read a plain value starting with {v[:2].strip()!r} as text; quote the value")
        return None
    if ": " in v or v.endswith(":"):
        fail(where, f"{key}: a plain value cannot contain ': '; quote the value")
        return None
    return v


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(path, "must start with a '---' frontmatter line")
        return {}
    end = text.find("\n---\n", 4)
    if end == -1:
        fail(path, "frontmatter has no closing '---' line")
        return {}
    data: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):(?:\s+(.*))?$", line)
        if not m:
            fail(path, f"frontmatter line is not a flat 'key: value': {line!r}")
            continue
        key, raw = m.group(1), (m.group(2) or "")
        if key in data:
            fail(path, f"{key} appears twice")
        if key == "disable-model-invocation":
            if raw.split(" #", 1)[0].strip() == "true":
                data[key] = "true"
            else:
                fail(path, "disable-model-invocation must be the bare word true; quoted, Pi and others read a string")
            continue
        value = scalar(raw, path, key)
        if value is not None:
            data[key] = value
    return data


def openai_yaml(path: Path) -> dict[str, dict[str, str]]:
    data: dict[str, dict[str, str]] = {}
    section = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        top = re.match(r"^([a-z_]+):\s*(?:#.*)?$", line)
        sub = re.match(r"^  ([a-z_]+):\s+(.+)$", line)
        if top:
            section = top.group(1)
            data[section] = {}
        elif sub and section:
            key, raw = sub.group(1), sub.group(2)
            if key == "allow_implicit_invocation":
                if raw.split(" #", 1)[0].strip() == "false":
                    data[section][key] = "false"
                else:
                    fail(path, "allow_implicit_invocation must be the bare word false; Codex reads anything else as true")
                continue
            value = scalar(raw, path, key)
            if value is not None:
                data[section][key] = value
        else:
            fail(path, f"unexpected line: {line!r}")
    return data


# Markdown: links and anchors, read the way GitHub renders them.
def strip_fences(text: str) -> str:
    """Blank out fenced blocks: what they hold is example text, not a reference."""
    out, fence = [], None
    for line in text.splitlines():
        s = line.lstrip()
        if fence:
            if re.match(re.escape(fence[0]) + "{" + str(len(fence)) + ",}\\s*$", s):
                fence = None
            out.append("")
            continue
        m = re.match(r"(`{3,}|~{3,})", s)
        if m:
            fence = m.group(1)
            out.append("")
            continue
        out.append(line)
    return "\n".join(out)


def strip_code(text: str) -> str:
    """Blank out fenced blocks and inline code spans."""
    return "\n".join(re.sub(r"(`+)(?:(?!\1).)+?\1", "", line) for line in strip_fences(text).splitlines())


def heading_text(raw: str) -> str:
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", raw)
    t = re.sub(r"(`+)(.+?)\1", r"\2", t)
    t = re.sub(r"(?<!\w)(\*\*|__)(?!\s)(.+?)(?<!\s)\1(?!\w)", r"\2", t)
    t = re.sub(r"(?<!\w)(\*|_)(?!\s)(.+?)(?<!\s)\1(?!\w)", r"\2", t)
    return t.strip()


def anchors(path: Path) -> set[str]:
    seen: dict[str, int] = {}
    out = set()
    for line in strip_fences(path.read_text(encoding="utf-8")).splitlines():
        m = re.match(r"^ {0,3}#{1,6}\s+(.*?)\s*#*\s*$", line)
        if not m:
            continue
        base = SLUG_DROP_RE.sub("", heading_text(m.group(1)).lower()).replace(" ", "-")
        n = seen.get(base, 0)
        out.add(base if n == 0 else f"{base}-{n}")
        seen[base] = n + 1
    return out


def check_links(f: Path, inside: Path | None) -> None:
    text = strip_code(f.read_text(encoding="utf-8"))
    targets = INLINE_LINK_RE.findall(text) + REF_DEF_RE.findall(text)
    for target in targets:
        target = target.strip("<>")
        if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
            continue
        path_part, _, anchor = target.partition("#")
        dest = (f.parent / path_part).resolve() if path_part else f.resolve()
        if not dest.exists():
            fail(f, f"link target does not exist: {target}")
            continue
        if inside is not None and inside not in dest.parents and dest != inside:
            fail(f, f"link leaves the skill folder ({target}); the skill must work installed alone")
        if anchor and dest.is_file() and dest.suffix == ".md" and anchor not in anchors(dest):
            fail(f, f"anchor #{anchor} not found in {rel(dest)}")


# 1. Skill folders and frontmatter
if not SKILLS.is_dir():
    print(f"no skills/ folder under {ROOT}")
    sys.exit(1)

for stray in sorted(p for p in SKILLS.iterdir() if p.is_file() and p.suffix == ".md"):
    fail(stray, "Markdown files directly in skills/ are loaded as skills by Pi; move it out")

skills: dict[str, dict[str, str]] = {}
for d in sorted(p for p in SKILLS.iterdir() if p.is_dir() and not p.name.startswith(".")):
    sk = d / "SKILL.md"
    if not sk.is_file():
        fail(d, "has no SKILL.md")
        continue
    fm = frontmatter(sk)
    name = fm.get("name", "")
    if name != d.name:
        fail(sk, f"name '{name}' must equal the folder name '{d.name}'")
    if not NAME_RE.match(name) or len(name) > 64:
        fail(sk, "name must be lowercase letters, digits and single hyphens, at most 64 characters")
    desc = fm.get("description", "")
    if not desc:
        fail(sk, "description is missing")
    if len(desc) > 1024:
        fail(sk, f"description is {len(desc)} characters; the limit is 1024")
    if "<" in desc or ">" in desc:
        fail(sk, "description contains an angle bracket; some uploaders reject it")
    if fm.get("license") != "MIT":
        fail(sk, "license: MIT is missing from the frontmatter")
    lines = sk.read_text(encoding="utf-8").count("\n")
    if lines > MAX_SKILL_LINES:
        fail(sk, f"{lines} lines; move branch-only material behind a pointer (limit {MAX_SKILL_LINES})")
    skills[d.name] = fm

user_invoked = {n for n, fm in skills.items() if fm.get("disable-model-invocation") == "true"}
model_invoked = set(skills) - user_invoked

# 1b. A model-invoked description is a short pointer: what the skill is, then when to use it
for name in sorted(model_invoked):
    desc = skills[name].get("description", "")
    if len(desc) > MAX_POINTER:
        fail(SKILLS / name / "SKILL.md", f"description is {len(desc)} characters; a model-invoked description sits in "
             f"every session, so keep it to {MAX_POINTER}: what the skill is, then when to use it, with the steps in the body")

# 2. Codex metadata agrees with the frontmatter
for name in skills:
    y = SKILLS / name / "agents" / "openai.yaml"
    if not y.is_file():
        fail(y, "missing; every skill carries interface.display_name and interface.short_description")
        continue
    data = openai_yaml(y)
    for key in ("display_name", "short_description"):
        if not data.get("interface", {}).get(key):
            fail(y, f"interface.{key} is missing")
    implicit = data.get("policy", {}).get("allow_implicit_invocation")
    if name in user_invoked and implicit != "false":
        fail(y, "user-invoked skill: set policy.allow_implicit_invocation: false")
    if name in model_invoked and implicit == "false":
        fail(y, "model-invoked skill: remove policy.allow_implicit_invocation, or make the skill user-invoked")

# 2b. A user-invoked skill guards itself on harnesses that ignore the flag
GUARD = ("Run this skill only when the user asked for it by name, as a command or in words. "
         "If you loaded it on your own, stop and tell the user what it does and how to start it.")
for name in sorted(user_invoked):
    body = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[-1]
    if GUARD not in body:
        fail(SKILLS / name / "SKILL.md", "user-invoked skill: put the guard sentence under the title (see GUARD in scripts/check.py)")
    else:
        lines = [l for l in body.split("\n") if l.strip()]
        if len(lines) < 2 or not lines[0].startswith("# ") or lines[1] != GUARD:
            fail(SKILLS / name / "SKILL.md", "user-invoked skill: the guard sentence must be the first line under the title")
for name in sorted(model_invoked):
    if GUARD in (SKILLS / name / "SKILL.md").read_text(encoding="utf-8"):
        fail(SKILLS / name / "SKILL.md", "model-invoked skill: remove the user-invoked guard sentence")

# 3. Inside each skill: links stay in the folder, composition reaches only model-invoked skills
for name in skills:
    base = (SKILLS / name).resolve()
    for f in md_files(base):
        check_links(f, base)
        text = strip_fences(f.read_text(encoding="utf-8"))
        for target in LOAD_RE.findall(text):
            if target not in skills:
                fail(f, f"loads `{target}`, which is not a skill in this set")
            elif target in user_invoked:
                fail(f, f"loads `{target}`, which is user-invoked; tell the user to run it instead")
        if MULTI_LOAD_RE.search(text):
            fail(f, "loads two skills in one sentence; write one 'Load the `x` skill' per skill")
        for sentence in re.split(r"(?<=[.;:])\s", text):
            for target in VERB_RE.findall(sentence):
                if target in user_invoked and "user" not in sentence:
                    fail(f, f"reaches for `{target}`, which is user-invoked; tell the user to run it instead")
    scripts = base / "scripts"
    for script in sorted(scripts.iterdir()) if scripts.is_dir() else []:
        if script.is_file() and not os.access(script, os.X_OK):
            fail(script, "helper scripts must be executable (chmod +x)")
    lic = base / "LICENSE.md"
    if not lic.is_file():
        fail(lic, "missing; a skill installed alone must carry its license notice")

# 4. Copies stay identical to their source
licenses = {p: p.read_bytes() for p in sorted(SKILLS.glob("*/LICENSE.md"))}
if licenses:
    first, first_bytes = next(iter(licenses.items()))
    for p, b in licenses.items():
        if b != first_bytes:
            fail(p, f"differs from {rel(first)}; keep every skill's LICENSE.md identical")
    text = first_bytes.decode("utf-8")
    for holder in LICENSE_HOLDERS:
        if holder not in text:
            fail(first, f"does not name {holder}")
for filename, source in SHARED_COPIES.items():
    for copy in sorted(SKILLS.rglob(filename)):
        if copy.resolve() != source.resolve() and copy.read_bytes() != source.read_bytes():
            fail(copy, f"differs from {rel(source)}; copy the source over it")


# 5. Manifests list every skill and agree on the version
def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        fail(path, f"unreadable JSON: {e}")
        return {}


plugin = load_json(ROOT / ".claude-plugin" / "plugin.json")
market = load_json(ROOT / ".claude-plugin" / "marketplace.json")
package = load_json(ROOT / "package.json")

listed = {p.removeprefix("./skills/").rstrip("/") for p in plugin.get("skills", [])}
if len(listed) != len(plugin.get("skills", [])):
    fail(ROOT / ".claude-plugin/plugin.json", "duplicate entries in the skills array")
for missing in sorted(set(skills) - listed):
    fail(ROOT / ".claude-plugin/plugin.json", f"skills array is missing ./skills/{missing}")
for extra in sorted(listed - set(skills)):
    fail(ROOT / ".claude-plugin/plugin.json", f"skills array lists ./skills/{extra}, which does not exist")

version = package.get("version")
if not isinstance(version, str) or not version.strip():
    fail(ROOT / "package.json", "version must be a non-empty string")
if plugin.get("version") != version:
    fail(ROOT / ".claude-plugin/plugin.json", f"version {plugin.get('version')} differs from package.json {version}")
entries = [p for p in market.get("plugins", []) if p.get("name") == plugin.get("name")]
if len(entries) != 1:
    fail(ROOT / ".claude-plugin/marketplace.json", f"expected exactly one entry named {plugin.get('name')}")
elif entries[0].get("version") != version:
    fail(ROOT / ".claude-plugin/marketplace.json", f"version {entries[0].get('version')} differs from package.json {version}")

if "./skills" not in package.get("pi", {}).get("skills", []):
    fail(ROOT / "package.json", "pi.skills must include ./skills")

changelog = ROOT / "CHANGELOG.md"
if changelog.is_file():
    m = re.search(r"^## (\S+)", changelog.read_text(encoding="utf-8"), flags=re.M)
    if not m or m.group(1) != version:
        fail(changelog, f"the newest entry must be ## {version}")
else:
    fail(changelog, "missing")

# 6. Docs: one page per skill with the same sections, every link resolves, the README names every skill
#    and its two tables follow the invocation flags
docs = ROOT / "docs" / "skills"
pages = {p.stem for p in docs.glob("*.md")} if docs.is_dir() else set()
for missing in sorted(set(skills) - pages):
    fail(docs / f"{missing}.md", "every skill needs a docs page")
for extra in sorted(pages - set(skills)):
    fail(docs / f"{extra}.md", "page for a skill that does not exist; archive or remove it")
for page in sorted(docs.glob("*.md")):
    page_text = page.read_text(encoding="utf-8")
    if not page_text.startswith("# "):
        fail(page, "start the page with an H1 title")
    heads = re.findall(r"^## (.+?)\s*$", strip_fences(page_text), re.M)
    found = [heads.index(s) for s in DOC_SECTIONS if s in heads]
    for missing in [s for s in DOC_SECTIONS if s not in heads]:
        fail(page, f"no '## {missing}' section; every page has: {', '.join(DOC_SECTIONS)}")
    if found != sorted(found):
        fail(page, f"put the sections in this order: {', '.join(DOC_SECTIONS)}")

# Eval inputs and grading criteria ship with the skills but stay out of their prompts.
prompts = ROOT / "eval-prompts"
for name in sorted(skills):
    for leaf in ("prompts.md", "criteria.md"):
        path = prompts / name / leaf
        if not path.is_file() or not path.read_text(encoding="utf-8").strip():
            fail(path, "every skill needs sample prompts and grading criteria")
if prompts.is_dir():
    for folder in sorted(prompts.iterdir()):
        if folder.is_dir() and not folder.name.startswith(".") and folder.name not in skills:
            fail(folder, "eval prompts for a skill that does not exist")


def table_skills(text: str, marker: str) -> set[str] | None:
    """Skill names in the first column of the table that follows a bold marker line; None without the marker."""
    at = text.find(marker)
    if at == -1:
        return None
    names, started = set(), False
    for line in text[at:].splitlines()[1:]:
        if line.startswith("|"):
            started = True
            m = re.match(r"^\|\s*`([a-z0-9-]+)`\s*\|", line)
            if m:
                names.add(m.group(1))
        elif started:
            break
    return names


readme = ROOT / "README.md"
if readme.is_file():
    text = readme.read_text(encoding="utf-8")
    for name in sorted(skills):
        if f"`{name}`" not in text:
            fail(readme, f"does not mention `{name}`")
    for marker, want, kind in (("**Lệnh**", user_invoked, "user-invoked"), ("**Kỷ luật**", model_invoked, "model-invoked")):
        got = table_skills(text, marker)
        if got is None:
            fail(readme, f"no {marker} line; the skill tables follow it, one for each kind of invocation")
            continue
        for name in sorted(want - got):
            fail(readme, f"`{name}` is {kind}: list it in the table under {marker}")
        for name in sorted(got - want):
            fail(readme, f"the table under {marker} lists `{name}`, which is not {kind}")
else:
    fail(readme, "missing")

for f in md_files(ROOT):
    if SKILLS in f.parents:
        continue
    check_links(f, None)
for f in md_files(ROOT):
    if EM_DASH in f.read_text(encoding="utf-8"):
        fail(f, "contains an em dash; rewrite the sentence with a colon, a semicolon or a full stop")

# 7. Language: skills in English, docs for people in Vietnamese
for f in sorted(SKILLS.rglob("*")):
    if f.is_file() and f.suffix in (".md", ".yaml", ".sh", ".py") and VIETNAMESE_RE.search(f.read_text(encoding="utf-8")):
        fail(f, "Vietnamese text in a skill; write skills in English and docs for people in Vietnamese")
for entry in PEOPLE_DOCS:
    target = ROOT / entry
    for f in (md_files(target) if target.is_dir() else [target] if target.is_file() else []):
        body = "\n".join(l for l in strip_code(f.read_text(encoding="utf-8")).splitlines() if not l.lstrip().startswith("#"))
        if not VIETNAMESE_RE.search(body):
            fail(f, "no Vietnamese outside headings and code; docs for people are written in Vietnamese")


# 8. Release trail since --base: a version bump for every change, a changelog line for every skill removed
def semver(v: str) -> tuple[int, ...]:
    return tuple(int(x) for x in re.findall(r"\d+", v or "")[:3])


if OPTS.base:
    def git(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)

    if git("rev-parse", "--verify", "--quiet", OPTS.base + "^{commit}").returncode != 0:
        fail(ROOT, f"--base {OPTS.base} is not a commit here; fetch it first (git fetch origin <branch>)")
    else:
        changed = git("diff", "--name-only", OPTS.base).stdout.split()
        changed += git("ls-files", "--others", "--exclude-standard").stdout.split()
        try:
            base_version = json.loads(git("show", f"{OPTS.base}:package.json").stdout).get("version", "")
        except json.JSONDecodeError:
            base_version = ""
        if changed and semver(version) <= semver(base_version):
            fail(ROOT / "package.json", f"files changed since {OPTS.base} but the version is {version}, not above {base_version}; "
                 "bump it in package.json and both .claude-plugin/ files, and add a CHANGELOG entry")
        base_skills = set(git("ls-tree", "-d", "--name-only", f"{OPTS.base}:skills").stdout.split())
        entries = re.split(r"^## ", changelog.read_text(encoding="utf-8"), flags=re.M) if changelog.is_file() else []
        newest = entries[1] if len(entries) > 1 else ""
        for gone in sorted(base_skills - set(skills)):
            if f"`{gone}`" not in newest:
                fail(changelog, f"`{gone}` was removed or renamed since {OPTS.base}: name it and what replaces it in the newest entry")

# Report
print(f"{len(skills)} skills: {len(user_invoked)} user-invoked, {len(model_invoked)} model-invoked")
always_on = sum(len(skills[n].get("description", "")) for n in model_invoked)
template = SKILLS / "setup" / "templates" / "agents-md.md"
template_chars = len(template.read_text(encoding="utf-8")) if template.is_file() else 0
print(f"always in context: model-invoked descriptions {always_on} characters (about {always_on // 4} tokens); "
      f"AGENTS.md template {template_chars} characters (about {template_chars // 4} tokens)")
if errors:
    print(f"{len(errors)} problem(s):")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print("all checks passed")
