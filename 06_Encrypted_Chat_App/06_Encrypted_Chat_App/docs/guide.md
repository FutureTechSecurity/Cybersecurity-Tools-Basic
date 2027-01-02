# Working with Encrypted local chat

Exchange authenticated messages between two local terminal sessions through a SQLite mailbox.

## Input

[sample.json](../test_data/sample.json) · Maximum main input size of 8 MiB.

JSON. The following shape follows the first sample item. Field names inside maps such as identifiers, addresses and routes are examples. See the full fixture for optional and nullable values.

```text
[{"sender": string, "text": string}]
```

## Try a change

The demo encrypts JSON messages, stores only tokens in SQLite and verifies the round trip. Terminal chat uses a persistent local database. Losing the key makes its messages unreadable.

## Read the result

The example produces these values.

**Messages** 2 | **Round trip** True

`python main.py --out output` writes the full JSON and a standalone HTML view. Each HTML table shows up to 200 entries. Check the JSON for longer lists. Files in `output/` are ignored by Git. The versioned reports/ directory contains only the bundled sample run.

## Implementation

[The project module](../src/project.py) implements `analyze`. The [entry point](../main.py) calls a format-specific loader when needed. The [behavior test](../tests/test_project.py) shows how to call the module directly.

- [chat.py](../chat.py)

## Scope

This is a shared-key classroom chat. Participants share the same key and can impersonate one another. Local file permissions and key handling matter. Demo keys exist only in memory.

## Reproduce the checks

From this project folder, run `python -m unittest discover -s tests -v`. The bundled [run log](../reports/test-results.txt) records 4 passed and 0 skipped checks.
