Keystroke privacy lab

Measure typing rhythm and correction counts using a visible practice prompt or a synthetic event trace.

Use Python 3.11 or later from this directory.
python main.py
python main.py --out output
python -m unittest discover -s tests -v

See README.md and docs/guide.md. Open reports/report.html to see the example without running Python.

Only event categories and elapsed milliseconds are retained. The practice window handles its own focused input and never records typed characters. Use demo text only.
