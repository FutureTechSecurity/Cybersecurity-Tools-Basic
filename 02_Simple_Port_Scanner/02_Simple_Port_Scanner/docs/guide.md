# Working with Local port inventory

Summarize listening TCP sockets from a saved inventory or the local operating system.

## Input

[sample.json](../test_data/sample.json) · Maximum main input size of 8 MiB.

JSON. The following shape follows the first sample item. Field names inside maps such as identifiers, addresses and routes are examples. See the full fixture for optional and nullable values.

```text
[{"address": string, "port": integer}]
```

## Try a change

Change a loopback address to a wildcard address and compare the review total. The live inventory may omit sockets the current account cannot see.

## Read the result

The example produces these values.

**Listeners** 3 | **For review** 1

`python main.py --out output` writes the full JSON and a standalone HTML view. Each HTML table shows up to 200 entries. Check the JSON for longer lists. Files in `output/` are ignored by Git. The versioned reports/ directory contains only the bundled sample run.

## Implementation

[The project module](../src/project.py) implements `analyze`. The [entry point](../main.py) calls a format-specific loader when needed. The [behavior test](../tests/test_project.py) shows how to call the module directly.

- [local.py](../local.py)

## Scope

This reads local socket metadata only. A wildcard bind can include external interfaces. Reachability depends on the network and firewall.

## Reproduce the checks

From this project folder, run `python -m unittest discover -s tests -v`. The bundled [run log](../reports/test-results.txt) records 5 passed and 0 skipped checks. Install the optional packages to enable integration checks that depend on them.
