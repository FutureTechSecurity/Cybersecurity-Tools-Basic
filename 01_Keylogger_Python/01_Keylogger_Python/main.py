"""Run the bundled example or analyze a local file."""

import argparse
import json
from pathlib import Path
import sys

from src import project
from src.report import render

BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "test_data" / "sample.json"
TITLE = "Keystroke privacy lab"
DESCRIPTION = "Measure typing rhythm and correction counts using a visible practice prompt or a synthetic event trace."


def run(path):
    if not path.is_file():
        raise ValueError("Please specify an existing input file")
    if path.stat().st_size > 8 * 1024 * 1024:
        raise ValueError("Input exceeds the project size limit")
    if hasattr(project, "load"):
        data = project.load(path)
    else:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not data or not isinstance(data, list):
        raise ValueError("Expected a nonempty list. See test_data/sample.json for the input format.")
    return project.analyze(data)


def main():
    parser = argparse.ArgumentParser(description=DESCRIPTION)
    parser.add_argument("input", type=Path, nargs="?", default=SAMPLE,
                        help="Input file. Defaults to test_data/sample.json")
    parser.add_argument("--out", type=Path, metavar="FOLDER",
                        help="Save report.json and report.html in this folder")
    args = parser.parse_args()
    try:
        result = run(args.input)
        text = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False)
        if args.out:
            args.out.mkdir(parents=True, exist_ok=True)
            html = render(TITLE, DESCRIPTION, args.input.name, result)
            for name, value in (("report.json", text + "\n"), ("report.html", html)):
                target = args.out / name
                if target.resolve() == args.input.resolve() or target.is_symlink():
                    raise ValueError("Choose a different output folder")
                target.write_text(value, encoding="utf-8")
        print(text)
    except (OSError, ValueError, KeyError, TypeError, IndexError, AttributeError,
            ArithmeticError, ImportError, RecursionError) as error:
        parser.error(f"{type(error).__name__} – {error}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
