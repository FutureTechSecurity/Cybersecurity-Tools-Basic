SFTP file transfer

Prepare a single-file upload or download and run it explicitly through OpenSSH SFTP.

Use Python 3.11 or later from this directory.
python main.py
python main.py --out output
python -m unittest discover -s tests -v

See README.md and docs/guide.md. Open reports/report.html to see the example without running Python.

The default run only validates the plan. Transfers require a trusted host key already in known_hosts and working key-based authentication. An upload can replace a remote file.
