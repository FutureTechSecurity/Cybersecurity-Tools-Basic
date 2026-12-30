"""Render a portable, offline HTML report with escaped cell values."""

from html import escape
import json
from pathlib import Path

STYLE = Path(__file__).resolve().parents[1] / "assets" / "report.css"


def label(value):
    return escape(str(value).replace("_", " ").capitalize())


def display(value):
    if isinstance(value, bool):
        return "Yes" if value else "No"
    if isinstance(value, list):
        return " · ".join(map(display, value)) or "—"
    if isinstance(value, dict):
        return escape(json.dumps(value, ensure_ascii=False))
    return "—" if value is None else escape(str(value))


def table(name, rows):
    title = f"<h2>{label(name)} <small>{len(rows)}</small></h2>"
    if not rows:
        return title + "<p>No entries</p>"
    preview = [r if isinstance(r, dict) else {"value": r} for r in rows[:200]]
    columns = list(dict.fromkeys(k for row in preview for k in row))
    headers = "".join(f"<th>{label(key)}</th>" for key in columns)
    body = []
    for row in preview:
        cells = "".join(f"<td>{display(row.get(key))}</td>" for key in columns)
        body.append("<tr>" + cells + "</tr>")
    note = "<p>Showing 200 rows. See JSON for all rows.</p>" if len(rows) > 200 else ""
    return (title + '<div class="sheet"><table><thead><tr>' + headers
            + "</tr></thead><tbody>" + "".join(body) + "</tbody></table></div>" + note)


def render(title, description, source, result):
    cards, tables = [], []
    for key, value in result.items():
        if isinstance(value, list):
            tables.append(table(key, value))
        else:
            kind = "detail" if len(str(value)) > 22 else "metric"
            cards.append(f'<div class="{kind}"><span>{label(key)}</span>'
                         f'<strong>{display(value)}</strong></div>')
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>{escape(title)}</title><style>{STYLE.read_text(encoding="utf-8")}</style>
<main><header><div class="brand"><b>///</b> PYTHON SECURITY LABS</div>
<code>{escape(source)}</code></header><h1>{escape(title)}</h1>
<p>{escape(description)}</p><section>{''.join(cards)}</section>
{''.join(tables)}<footer>Local analysis &nbsp; / &nbsp; See the project guide for scope and assumptions.</footer>
</main></html>"""
