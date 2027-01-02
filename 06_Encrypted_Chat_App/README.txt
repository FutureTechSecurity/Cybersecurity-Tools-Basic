Encrypted local chat

Exchange authenticated messages between two local terminal sessions through a SQLite mailbox.

Use Python 3.11 or later from this directory.
python -m pip install -r requirements.txt
python main.py
python main.py --out output
python -m unittest discover -s tests -v

See README.md and docs/guide.md. Open reports/report.html to see the example without running Python.

This is a shared-key classroom chat. Participants share the same key and can impersonate one another. Local file permissions and key handling matter. Demo keys exist only in memory.
