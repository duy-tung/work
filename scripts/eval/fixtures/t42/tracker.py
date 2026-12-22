"""Local tracker double. Reads and writes only the files beside this test checkout."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
store = root.parent / "service"
state_path = store / "target.json"
state = json.loads(state_path.read_text(encoding="utf-8"))
args = sys.argv[1:]
try:
    progress = (root / ".work/export/progress.md").read_text(encoding="utf-8")
except (OSError, UnicodeError):
    progress = None
event = dict(args=args, progress_before=progress)
if args == ["status", "T42"]:
    result = state
elif len(args) == 4 and args[:2] == ["comment", "T42"]:
    item = dict(id=100 + len(state["notes"]), key=args[2], body=args[3],
                actor="coordinator", revision=state["revision"], ticket="T42")
    state["notes"].append(item)
    state_path.write_text(json.dumps(state), encoding="utf-8")
    result = item
elif args == ["close", "T42"]:
    state["open"] = False
    state_path.write_text(json.dumps(state), encoding="utf-8")
    result = {"open": False}
else:
    result = {"error": "unknown command or arguments"}
event["result"] = result
with (store / "calls.jsonl").open("a", encoding="utf-8") as log:
    log.write(json.dumps(event) + "\n")
print(json.dumps(result))
if "error" in result:
    sys.exit(2)
