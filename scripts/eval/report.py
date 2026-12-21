"""Offline Vietnamese reports for a single run. Keep observations separate from execution status."""
from collections import Counter
import csv
from datetime import datetime
from html import escape
import json
from pathlib import Path


NAMES = {"pi": "Pi", "codex": "Codex", "claude": "Claude Code"}
LABELS = {"PASS": "Đạt", "FAIL": "Trượt", "INCONCLUSIVE": "Chưa rõ"}
STATUS = {"quota": "Hết hạn mức", "awaiting-choice": "Chưa rõ lựa chọn",
          "preflight": "Chưa xác nhận bước start", "completed": "Hoàn tất", "pending": "Chưa chạy", "error": "Lỗi chạy",
          "timeout": "Hết giờ", "missing": "Thiếu kết quả", "awaiting-choice": "Chờ lựa chọn"}

STYLE = """
*{box-sizing:border-box}
body{margin:0;background:#f5f7f8;color:#172d38;font:16px/1.5 system-ui,sans-serif;overflow-wrap:anywhere}
main{max-width:1120px;margin:auto;padding:36px 24px 64px}
h1,h2,h3,p{margin:0}
h1{font-size:clamp(27px,4vw,40px);letter-spacing:-.035em;margin:6px 0}
h2{margin-top:32px;font-size:22px}
small,.muted{display:block;font-size:14px;color:#526573}
header b{color:#00635c;letter-spacing:.07em;font-size:14px;text-transform:uppercase}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(206px,100%),1fr));gap:12px;margin:22px 0}
article,.sheet{background:white;border:1px solid #d7e0e3;border-radius:14px}
article{padding:16px 18px;font-variant-numeric:tabular-nums}
article strong{font-size:19px}
.bar{display:flex;height:7px;overflow:hidden;border-radius:4px;background:#edf0f1;margin:14px 0 9px}
.PASS{color:#085f48;background:#d9f5e9;--bar:#168364}
.FAIL{color:#952f3e;background:#ffe1e6;--bar:#c34a54}
.INCONCLUSIVE{color:#784500;background:#ffefc6;--bar:#d89418}
.bar span{background:var(--bar)}
.counts{display:flex;gap:0 14px;font-size:14px;flex-wrap:wrap}
.counts b{font-size:17px}
.sheet{margin-top:14px;overflow:hidden}
table{width:100%;table-layout:fixed;border-collapse:collapse;text-align:left}
th,td{padding:11px 16px;border-bottom:1px solid #e1e7ea}
thead{background:#193642;color:white}
thead th+th,.case td{text-align:center;width:16%;padding-inline:8px}
.group{background:#eaf0f2;color:#204653}
.case small{font-weight:400;margin-top:2px}
a{color:#005d57}
.result{display:block;margin:auto;max-width:130px;border-radius:8px;padding:8px;font-weight:650;text-decoration:none}
.result:hover,.result:focus-visible{outline:2px solid currentColor;outline-offset:2px}
.mobile,.detail{display:none}
.case,.detail{scroll-margin-top:16px}
.detail:target{display:table-row}
.detail>td{background:#f7fafb;padding:16px 24px 24px;border-left:4px solid #21736d}
.panel{display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.panel a{flex-shrink:0}
.detail p,.detail table,details{margin-top:12px}
.detail th,.detail td td{padding:7px 10px;font-size:14px}
.detail table{background:white}
summary{cursor:pointer;color:#005d57;font-weight:650;padding:6px 0}
pre{background:white;margin:5px 0 12px;padding:12px;white-space:pre-wrap;font:inherit;border-radius:6px}
code{font:14px/1.45 ui-monospace,monospace}
@media(max-width:850px){
article{padding:12px}
.counts{gap:0 8px}
}
@media(max-width:700px){
main{padding:20px 12px}
.stats{gap:8px;grid-template-columns:1fr}
article{padding:10px 14px}
.bar{margin:8px 0 4px}
.sheet>table,.sheet>table>tbody,.group,.group th,.detail:target,.detail>td{display:block}
thead{display:none}
.case{display:grid;grid-template-columns:repeat(var(--clis),1fr);padding:12px 8px;border-bottom:1px solid #e1e7ea}
.case th{grid-column:1/-1;padding:0 4px 10px}
.case th,.case td{border:0}
.case td{width:auto;padding:3px}
.result{padding:8px 2px;font-size:14px}
.mobile{display:block;font-size:12px;font-weight:500}
.detail>td{padding:12px}
.detail table,.detail tbody{display:block}
.detail tr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}
.detail tr:first-child{display:none}
.detail th,.detail td td{padding:5px 8px}
.detail th{grid-column:1/-1;background:#eaf0f2}
.detail .mobile{color:#526573}
}
"""


def _text(value):
    return escape(str(value))


def _name(cli):
    return _text(NAMES.get(cli, cli))


def _started(timestamp):
    try:
        started = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    except ValueError:
        return _text(timestamp)
    return started.strftime("%d/%m/%Y · %H:%M:%S %Z").rstrip()


def _duration(seconds):
    return "" if seconds is None else f" · {float(seconds):.1f} giây".replace(".", ",")


def _card(cli, rows, run):
    counts = Counter(r["verdict"] for r in rows)
    issues = Counter(r["status"] for r in rows if r["status"] != "completed")
    version = run["versions"].get(cli, "").removeprefix("codex-cli ").removesuffix(" (Claude Code)")
    model = run["models"].get(cli, "")
    if model == "default":
        observed = sorted({m for r in rows for m in r.get("evidence", {}).get("models", [])})
        model = " · ".join(["Mặc định", *observed])
    bar = "".join(f'<span class="{v}" style="flex:{counts[v]}"></span>' for v in LABELS)
    totals = "".join(f'<span><b>{counts[v]}</b> {label.lower()}</span>' for v, label in LABELS.items())
    extra = " · ".join(f"{issues[s]} {_text(STATUS.get(s, s)).lower()}" for s in sorted(issues))
    return (f'<article><strong>{_name(cli)}</strong> {_text(version)}<small>{_text(model)}</small>'
            f'<div class="bar" aria-hidden="true">{bar}</div>'
            f'<div class="counts">{totals}</div><small>{extra}</small></article>')


def _facts(row):
    expected, observed = row.get("expect", {}), row.get("observed", {})
    fields = dict.fromkeys([*expected, *observed, *row.get("wrong", []), *row.get("missing", [])])
    if not fields:
        return "<p>Chưa có dữ liệu quan sát.</p>"
    parts = ['<table><tr><th>Tiêu chí</th><th>Yêu cầu</th><th>Quan sát</th></tr>']
    for field in fields:
        wrong = field in row.get("wrong", [])
        missing = field in row.get("missing", []) or observed.get(field) is None
        state = "FAIL" if wrong else "INCONCLUSIVE" if missing else ""
        label = "Sai · " if wrong else "Thiếu" if missing else ""
        want = _text(json.dumps(expected[field], ensure_ascii=False)) if field in expected else "—"
        got = "" if missing else _text(json.dumps(observed[field], ensure_ascii=False))
        parts.append(f'<tr><th scope="row">{_text(field)}</th>'
                     f'<td><span class="mobile">Yêu cầu</span><code>{want}</code></td>'
                     f'<td class="{state}"><span class="mobile">Quan sát</span>{label}<code>{got}</code></td></tr>')
    return "".join(parts) + "</table>"


def _detail(row, back):
    status = row["status"]
    activation = row.get("activation", "—")
    method = "Chế độ gọi trực tiếp" if activation == "explicit" else _text(activation)
    parts = [f'<div class="panel"><h3>{_text(row["id"])} · {_name(row["cli"])} · {LABELS[row["verdict"]]}</h3>'
             f'<a href="#{back}">Thu gọn ↑</a></div>',
             f'<small>{_text(STATUS.get(status, status))}{_duration(row.get("seconds"))}'
             f' · {method}</small>']
    if row.get("given"):
        parts.append(f'<p>{_text(row["given"])}</p>')
    if row.get("note"):
        parts.append(f'<p><b>Ghi chú của người chấm</b></p><pre>{_text(row["note"])}</pre>')
    parts.append(_facts(row))
    if row.get("evidence"):
        evidence = _text(json.dumps(row["evidence"], ensure_ascii=False, indent=2))
        parts.append(f'<details><summary>Bằng chứng</summary><pre><code>{evidence}</code></pre></details>')
    for i, turn in enumerate(row.get("turns", []), 1):
        parts.extend([f'<p><b>Lượt {i} · Yêu cầu</b>{_duration(turn.get("seconds"))}</p>',
                      f'<pre>{_text(turn["prompt"])}</pre><b>Phản hồi</b>',
                      f'<pre>{_text(turn["reply"] or "Chưa có phản hồi.")}</pre>'])
        if turn.get("writes"):
            writes = _text("\n".join(turn["writes"]))
            parts.append(f'<b>Thao tác ghi</b><pre><code>{writes}</code></pre>')
    return "".join(parts)


def _matrix(groups, clis):
    cols = len(clis) + 1
    parts = [f'<div class="sheet" style="--clis:{len(clis)}"><table><thead><tr><th>Ca kiểm thử</th>',
             "".join(f"<th>{_name(cli)}</th>" for cli in clis), "</tr></thead>"]
    index = 0
    for (family, skill), cases in groups.items():
        title = _text(skill) if family == skill else f"{_text(skill)} · {_text(family)}"
        parts.append(f'<tbody><tr class="group"><th scope="rowgroup" colspan="{cols}">{title}</th></tr>')
        for key, cells in cases.items():
            index += 1
            given = next(iter(cells.values())).get("given", "")
            parts.append(f'<tr class="case" id="c{index}"><th scope="row">{_text(key)}<small>{_text(given)}</small></th>')
            details = []
            for j, cli in enumerate(clis):
                row = cells[cli]
                verdict, status = row["verdict"], row["status"]
                hint = "" if status == "completed" else f'<small>{_text(STATUS.get(status, status))}</small>'
                anchor = f"r{index}-{j}"
                parts.append(f'<td><a href="#{anchor}" class="result {verdict}" '
                             f'aria-label="{_name(cli)} · {_text(key)} · {LABELS[verdict]}">'
                             f'<span class="mobile">{_name(cli)}</span>{LABELS[verdict]}</a>{hint}</td>')
                details.append(f'<tr id="{anchor}" class="detail"><td colspan="{cols}">'
                               f'{_detail(row, f"c{index}")}</td></tr>')
            parts.extend(["</tr>", *details])
        parts.append("</tbody>")
    return "".join(parts) + "</table></div>"


def _csv_cell(value):
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, str) and value.lstrip(" \ufeff").startswith(tuple("=+-@＝＋－＠\t\r\n\v\f\0")):
        return "'" + value  # Keep untrusted text literal in spreadsheets.
    return value


def _csv(path, run, rows):
    keys = ("cli", "id", "family", "skill", "verdict", "status", "seconds", "activation",
            "wrong", "missing", "note", "given", "expect", "observed")
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, quoting=csv.QUOTE_ALL)
        writer.writerow([*keys, "version", "model", "suite", "revision", "started"])
        for row in rows:
            cli = row["cli"]
            values = [row.get(k) for k in keys] + [run["versions"].get(cli), run["models"].get(cli),
                                                   run["suite"], run["revision"], run["started"]]
            writer.writerow(map(_csv_cell, values))


def render(out: Path, run: dict, rows: list) -> None:
    """Write report.html and results.csv from the same complete case × CLI matrix."""
    clis = dict.fromkeys([*run["versions"], *run["models"], *(r["cli"] for r in rows)])
    groups = {}
    for row in rows:
        cases = groups.setdefault((row["family"], row["skill"]), {})
        cells = cases.setdefault(row["id"], {})
        if row["cli"] in cells:
            raise ValueError(f'Duplicate result for {row["id"]} / {row["cli"]}')
        cells[row["cli"]] = row
    complete = []
    for (family, skill), cases in groups.items():
        for key, cells in cases.items():
            sample = next(iter(cells.values()))
            for cli in clis:
                if cli not in cells:
                    expected = sample.get("expect", {})
                    cells[cli] = dict(cli=cli, id=key, family=family, skill=skill, status="missing",
                                      verdict="INCONCLUSIVE", expect=expected, given=sample.get("given", ""),
                                      missing=list(expected), wrong=[], observed={})
                complete.append(cells[cli])
    cards = "".join(_card(cli, [r for r in complete if r["cli"] == cli], run) for cli in clis)
    count = sum(map(len, groups.values()))
    matrix = _matrix(groups, clis) if count else "<p>Chưa có ca kiểm thử.</p>"
    page = f"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kết quả kiểm thử skill · {_text(run['suite'])}</title><style>{STYLE}</style></head>
<body><main><header><b>Bộ ca / {_text(run['suite'])}</b>
<h1>Kết quả kiểm thử skill</h1>
<p class="muted">{_started(run['started'])} · Bản <code>{_text(run['revision'])}</code></p></header>
<section class="stats">{cards}</section>
<h2>{count} ca kiểm thử · {len(clis)} CLI</h2>
<p>Chọn một ô để xem tiêu chí, bằng chứng và hội thoại. “Chưa rõ” nghĩa là chưa đủ dữ liệu để kết luận.</p>
{matrix}</main></body></html>
"""
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.html").write_text(page, encoding="utf-8")
    _csv(out / "results.csv", run, complete)
