# Working with Phishing URL review

Check a batch of web addresses for misleading host names, redirects and other visible warning signs.

## Input

[sample.json](../test_data/sample.json) · Maximum main input size of 8 MiB.

JSON. The following shape follows the first sample item. Field names inside maps such as identifiers, addresses and routes are examples. See the full fixture for optional and nullable values.

```text
[string]
```

## Try a change

Add a direct HTTPS URL and one with a destination parameter. Match each report row to the one-based position of the supplied address.

## Read the result

The example produces these values.

**Links** 4 | **Review** 3

`python main.py --out output` writes the full JSON and a standalone HTML view. Each HTML table shows up to 200 entries. Check the JSON for longer lists. Files in `output/` are ignored by Git. The versioned reports/ directory contains only the bundled sample run.

## Implementation

[The project module](../src/project.py) implements `analyze`. The [entry point](../main.py) calls a format-specific loader when needed. The [behavior test](../tests/test_project.py) shows how to call the module directly.


## Scope

Local heuristics can miss deceptive sites and flag legitimate links. No addresses are opened. Query strings and credentials are omitted from reports.

## Reproduce the checks

From this project folder, run `python -m unittest discover -s tests -v`. The bundled [run log](../reports/test-results.txt) records 4 passed and 0 skipped checks.
