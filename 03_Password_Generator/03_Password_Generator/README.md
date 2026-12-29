# Password generator

Generate random passwords with configurable length, character groups and exclusions.

**Generator** · Python 3.11 or newer

## Quick start

Open a terminal in this folder. The default demo uses only the Python standard library. On Windows, use `py -3` in place of `python` if needed.

```shell
python main.py
python main.py test_data/sample.json --out output
python -m unittest discover -s tests -v
```

Open [the bundled report](reports/report.html) or open `output/report.html` after the second command. The same data is available as JSON. The output command replaces report files in the selected folder.

## Additional commands

Run `python generate.py` to display passwords. Supply a different settings file with `python generate.py my_settings.json`.

## Example result

**Generated** 3 | **Values saved** False

![Report produced from the bundled example](screenshots/demo.png)

## Working with your own data

Copy [the example input](test_data/sample.json) to a new location. Keep its structure and supply its path as the first argument. See the [project guide](docs/guide.md) for the input format, logic and an exercise.

The report shows only aggregate properties. The separate generation command prints secrets in your terminal. Avoid shared screens and terminal logs.

## Files

- [main.py](main.py) runs the command line and loads the input.
- [src/project.py](src/project.py) contains the analysis.
- [src/report.py](src/report.py) and [assets/report.css](assets/report.css) produce the portable HTML report.
- [tests](tests/) contains executable checks. The [test log](reports/test-results.txt) records the included run.
- [reports/report.json](reports/report.json) holds the complete sample output.

This project can be copied into its own repository. Use synthetic or authorized data. Keep local reports, real identifiers and private configuration out of version control.
