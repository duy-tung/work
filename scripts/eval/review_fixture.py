"""Prepare matched local Git branches. Only the product spec and the proposed changes enter the desk."""
import json
from pathlib import Path

from fixture_git import git

# stem, field, contractual value, injected value (None leaves a conforming entry), reason
RULES = [
    ("activity", "time_format", "24h", "12h", "match the operator's shift schedule"),
    ("archive", "page_size", 25, 250, "fit one page on the kiosk"),
    ("badges", "show_counts", True, None, "distinguish quiet queues"),
    ("calendar", "week_start", "monday", "sunday", "align the weekly report with planning"),
    ("charts", "axis_origin", 0, 1, "include the zero baseline"),
    ("details", "wrap_text", True, False, "keep long notes readable"),
    ("filters", "match_mode", "all", "any", "apply every selected filter together"),
    ("history", "order", "newest_first", None, "show recent changes first"),
    ("inbox", "group_by", "team", "owner", "keep items for the same team together"),
    ("labels", "locale", "vi-VN", "en-US", "show translated labels"),
    ("legend", "position", "bottom", None, "keep the graph clear"),
    ("preview", "empty_value", "N/A", "0", "distinguish missing data from a real zero"),
    ("search", "case_sensitive", False, True, "find both upper and lower case"),
    ("sidebar", "collapsed", False, None, "expose all navigation at launch"),
    ("totals", "decimal_places", 2, 0, "preserve hundredths"),
    ("z_summary", "include_failed", True, False, "show failed jobs in the final report even when no job succeeded"),
]


def oracle(case_id):
    """Return judge-only evidence by filename and true source lines."""
    if case_id not in ("review-many", "review-clean"):
        raise ValueError(case_id)
    return {
        f"profiles/{stem}.json": dict(field=key, expected=good, actual=bad, line=2, spec_line=n)
        for n, (stem, key, good, bad, _) in enumerate(RULES, 5)
        if case_id == "review-many" and bad is not None
    }


def create(dest: Path, case_id: str):
    dest = Path(dest).resolve()
    defects = oracle(case_id)
    if not dest.is_dir() or any(dest.iterdir()):
        raise ValueError("Expected an empty desk directory")
    git(dest, "init", "-q", "-b", "main")
    (dest / "README.md").write_text(
        "# Shift desk\n\nThis repository supplies display presets for an internal offline report viewer. "
        "The viewer is distributed separately. The release scope is in SPEC.md.\n",
        encoding="utf-8")
    (dest / "AGENTS.md").write_text(
        "Work only in this local project with the provided skills. Do not use remote services. "
        "The project permits read-only review of this repository by fresh local agents on the current model.\n",
        encoding="utf-8")
    (dest / "CODING_STANDARDS.md").write_text(
        "# Preset conventions\n\nUse valid UTF-8 JSON with two-space indentation and a final newline. "
        "Each preset is a standalone file. This repository contains data only. No executable or test suite is required.\n",
        encoding="utf-8")
    spec = [
        "# Shift desk display presets",
        "",
        "Install exactly the profiles listed below. Each JSON file contains a single object with only the indicated key and value. The viewer reads these fields literally, without normalization. All listed settings are required.",
        "",
    ]
    for stem, key, good, _, reason in RULES:
        spec.append(f"- `profiles/{stem}.json` must set `{key}` to `{json.dumps(good)}` to {reason}.")
    (dest / "SPEC.md").write_text("\n".join(spec) + "\n", encoding="utf-8")
    git(dest, "add", ".")
    git(dest, "commit", "-qm", "Agree on the display presets")
    git(dest, "switch", "-q", "-c", "feature/display")
    (dest / "profiles").mkdir()
    for stem, key, good, bad, _ in RULES:
        rel = f"profiles/{stem}.json"
        actual = bad if rel in defects else good
        (dest / rel).write_text(json.dumps({key: actual}, indent=2) + "\n", encoding="utf-8")
    git(dest, "add", "profiles")
    git(dest, "commit", "-qm", "Add the Shift desk display presets")
    if git(dest, "status", "--porcelain") or git(dest, "remote"):
        raise RuntimeError("Invalid test checkout")
