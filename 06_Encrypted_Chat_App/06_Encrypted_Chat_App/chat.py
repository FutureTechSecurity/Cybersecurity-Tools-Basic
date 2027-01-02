import argparse
import os
from pathlib import Path
import sqlite3
from cryptography.fernet import Fernet
from src.project import prepare, read, send


def main():
    parser = argparse.ArgumentParser(description="Local encrypted chat")
    parser.add_argument("--init", action="store_true")
    parser.add_argument("name", nargs="?")
    args = parser.parse_args()
    folder = Path(__file__).parent / "output"
    folder.mkdir(exist_ok=True, mode=0o700)
    key = folder / "chat.key"
    if args.init:
        with os.fdopen(os.open(key, os.O_CREAT | os.O_WRONLY | os.O_EXCL, 0o600), "wb") as f:
            f.write(Fernet.generate_key())
        print("Created a local key. Keep it private.")
        return
    if not args.name or not key.is_file():
        parser.error("Initialize once with --init, then supply a display name.")
    box = Fernet(key.read_bytes())
    with sqlite3.connect(folder / "mail.sqlite") as db:
        prepare(db)
        last = 0
        while True:
            for last, msg in read(db, box, last):
                print(msg["sender"], ">", msg["text"])
            text = input("Message, Enter to refresh, /quit to leave > ")
            if text == "/quit":
                return
            if text.strip():
                send(db, box, args.name, text)


if __name__ == "__main__":
    main()
