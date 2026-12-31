Phishing URL review

Check a batch of web addresses for misleading host names, redirects and other visible warning signs.

Use Python 3.11 or later from this directory.
python main.py
python main.py --out output
python -m unittest discover -s tests -v

See README.md and docs/guide.md. Open reports/report.html to see the example without running Python.

Local heuristics can miss deceptive sites and flag legitimate links. No addresses are opened. Query strings and credentials are omitted from reports.
