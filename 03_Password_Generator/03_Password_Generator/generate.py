import argparse
import json
from pathlib import Path
from src.project import generate

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Display generated passwords once")
    parser.add_argument("settings", type=Path, nargs="?",
                        default=Path(__file__).parent / "test_data/sample.json")
    args = parser.parse_args()
    for value in generate(json.loads(args.settings.read_text(encoding="utf-8"))):
        print(value)
