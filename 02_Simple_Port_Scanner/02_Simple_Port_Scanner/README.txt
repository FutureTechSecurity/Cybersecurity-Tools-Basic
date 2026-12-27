Local port inventory

Summarize listening TCP sockets from a saved inventory or the local operating system.

Use Python 3.11 or later from this directory.
python main.py
python main.py --out output
python -m unittest discover -s tests -v

See README.md and docs/guide.md. Open reports/report.html to see the example without running Python.

This reads local socket metadata only. A wildcard bind can include external interfaces. Reachability depends on the network and firewall.
