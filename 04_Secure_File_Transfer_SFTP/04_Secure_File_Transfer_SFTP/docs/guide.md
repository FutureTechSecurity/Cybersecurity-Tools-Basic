# Working with SFTP file transfer

Prepare a single-file upload or download and run it explicitly through OpenSSH SFTP.

## Input

[sample.json](../test_data/sample.json) · Maximum main input size of 8 MiB.

JSON. The following shape follows the first sample item. Field names inside maps such as identifiers, addresses and routes are examples. See the full fixture for optional and nullable values.

```text
{"host": string, "user": string, "direction": string, "local": string, "remote": string,
"port": integer}
```

## Try a change

Use put to upload or get to download. Both parent directories must exist. Confirm the remote destination before upload. Downloads require a new file name. The example host is fictional.

## Read the result

The example produces these values.

**Mode** preview | **Destination** student@files.example.test | **Port** 22 | **Operation** put | **Local** test_data/hello.txt | **Remote** inbox/hello.txt

`python main.py --out output` writes the full JSON and a standalone HTML view. Each HTML table shows up to 200 entries. Check the JSON for longer lists. Files in `output/` are ignored by Git. The versioned reports/ directory contains only the bundled sample run.

## Implementation

[The project module](../src/project.py) implements `analyze`. The [entry point](../main.py) calls a format-specific loader when needed. The [behavior test](../tests/test_project.py) shows how to call the module directly.

- [transfer.py](../transfer.py)

## Scope

The default run only validates the plan. Transfers require a trusted host key already in known_hosts and working key-based authentication. An upload can replace a remote file.

## Reproduce the checks

From this project folder, run `python -m unittest discover -s tests -v`. The bundled [run log](../reports/test-results.txt) records 4 passed and 0 skipped checks.
