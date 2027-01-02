# Encrypted local chat

Exchange authenticated messages between two local terminal sessions through a SQLite mailbox.

**Encrypted local chat** · Python 3.11 or newer

## Quick start

Open a terminal in this folder. Install the cryptography package from requirements.txt before running the demo. On Windows, use `py -3` in place of `python` if needed.

```shell
python -m pip install -r requirements.txt
python main.py
python main.py test_data/sample.json --out output
python -m unittest discover -s tests -v
```

Open [the bundled report](reports/report.html) or open `output/report.html` after the second command. The same data is available as JSON. The output command replaces report files in the selected folder.

## Additional commands

Run `python chat.py --init` once. In two terminals in this folder run `python chat.py Asha` and `python chat.py Ravi`. Press Enter to refresh or type /quit. Keep the key and database under output/ private.

## Example result

**Messages** 2 | **Round trip** True

![Report produced from the bundled example](screenshots/demo.png)

## Working with your own data

Copy [the example input](test_data/sample.json) to a new location. Keep its structure and supply its path as the first argument. See the [project guide](docs/guide.md) for the input format, logic and an exercise.

This is a shared-key classroom chat. Participants share the same key and can impersonate one another. Local file permissions and key handling matter. Demo keys exist only in memory.

## Files

- [main.py](main.py) runs the command line and loads the input.
- [src/project.py](src/project.py) contains the analysis.
- [src/report.py](src/report.py) and [assets/report.css](assets/report.css) produce the portable HTML report.
- [tests](tests/) contains executable checks. The [test log](reports/test-results.txt) records the included run.
- [reports/report.json](reports/report.json) holds the complete sample output.

This project can be copied into its own repository. Use synthetic or authorized data. Keep local reports, real identifiers and private configuration out of version control.
