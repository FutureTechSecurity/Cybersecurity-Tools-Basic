# Working with Password generator

Generate random passwords with configurable length, character groups and exclusions.

## Input

[sample.json](../test_data/sample.json) · Maximum main input size of 8 MiB.

JSON. The following shape follows the first sample item. Field names inside maps such as identifiers, addresses and routes are examples. See the full fixture for optional and nullable values.

```text
{"length": integer, "groups": [string], "exclude": string, "count": integer}
```

## Try a change

Each selected character group contributes at least one character. The remaining characters come from the combined pool. A system random source shuffles the result.

## Read the result

The example produces these values.

**Generated** 3 | **Values saved** False

`python main.py --out output` writes the full JSON and a standalone HTML view. Each HTML table shows up to 200 entries. Check the JSON for longer lists. Files in `output/` are ignored by Git. The versioned reports/ directory contains only the bundled sample run.

## Implementation

[The project module](../src/project.py) implements `analyze`. The [entry point](../main.py) calls a format-specific loader when needed. The [behavior test](../tests/test_project.py) shows how to call the module directly.

- [generate.py](../generate.py)

## Scope

The report shows only aggregate properties. The separate generation command prints secrets in your terminal. Avoid shared screens and terminal logs.

## Reproduce the checks

From this project folder, run `python -m unittest discover -s tests -v`. The bundled [run log](../reports/test-results.txt) records 4 passed and 0 skipped checks.
