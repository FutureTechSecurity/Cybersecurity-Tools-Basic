# Working with Keystroke privacy lab

Measure typing rhythm and correction counts using a visible practice prompt or a synthetic event trace.

## Input

[sample.json](../test_data/sample.json) · Maximum main input size of 8 MiB.

JSON. The following shape follows the first sample item. Field names inside maps such as identifiers, addresses and routes are examples. See the full fixture for optional and nullable values.

```text
[{"ms": integer, "kind": string}]
```

## Try a change

Edit the times in the trace. Compare the median interval with the correction count. The window keeps aggregate information in memory.

## Read the result

The example produces these values.

**Events** 7 | **Median gap ms** 136.5 | **Corrections** 1

`python main.py --out output` writes the full JSON and a standalone HTML view. Each HTML table shows up to 200 entries. Check the JSON for longer lists. Files in `output/` are ignored by Git. The versioned reports/ directory contains only the bundled sample run.

## Implementation

[The project module](../src/project.py) implements `analyze`. The [entry point](../main.py) calls a format-specific loader when needed. The [behavior test](../tests/test_project.py) shows how to call the module directly.

- [practice.py](../practice.py)

## Scope

Only event categories and elapsed milliseconds are retained. The practice window handles its own focused input and never records typed characters. Use demo text only.

## Reproduce the checks

From this project folder, run `python -m unittest discover -s tests -v`. The bundled [run log](../reports/test-results.txt) records 4 passed and 0 skipped checks.
