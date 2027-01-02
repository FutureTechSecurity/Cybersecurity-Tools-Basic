"""Exchange authenticated messages between two local terminal sessions through a SQLite mailbox."""

import json
import sqlite3
from cryptography.fernet import Fernet


def prepare(db):
    db.execute("CREATE TABLE IF NOT EXISTS mail (id INTEGER PRIMARY KEY, token BLOB NOT NULL)")


def send(db, box, name, message):
    if not name.strip() or not message.strip() or len(message) > 2000:
        raise ValueError("Enter a name and 1–2000 message characters")
    body = json.dumps({"sender": name, "text": message}).encode()
    with db:
        db.execute("INSERT INTO mail(token) VALUES (?)", (box.encrypt(body),))


def read(db, box, after=0):
    for number, token in db.execute("SELECT id,token FROM mail WHERE id>? ORDER BY id", (after,)):
        yield number, json.loads(box.decrypt(token))


def analyze(messages):
    box = Fernet(Fernet.generate_key())
    with sqlite3.connect(":memory:") as db:
        prepare(db)
        for item in messages:
            send(db, box, item["sender"], item["text"])
        decoded = list(read(db, box))
        sizes = dict(db.execute("SELECT id, length(token) FROM mail"))
    return {"messages": len(decoded), "round_trip": [v for _, v in decoded] == messages,
            "mailbox": [{"message": i, "sender": m["sender"], "token_bytes": sizes[i]}
                        for i, m in decoded]}
