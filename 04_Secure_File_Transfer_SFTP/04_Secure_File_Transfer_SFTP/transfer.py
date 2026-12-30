import argparse
import json
from pathlib import Path
from src.project import analyze, transfer

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Single SFTP transfer")
    parser.add_argument("plan", type=Path)
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()
    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    print(analyze(plan))
    if args.execute:
        transfer(plan)
        print("SFTP finished.")
