"""Generate random passwords with configurable length, character groups and exclusions."""

import secrets
import string

GROUPS = {"lower": string.ascii_lowercase, "upper": string.ascii_uppercase,
          "digits": string.digits, "symbols": "!@#$%&*+-_=?"}


def generate(settings):
    length, count = settings["length"], settings.get("count", 1)
    names = settings["groups"]
    if not (12 <= length <= 256 and 1 <= count <= 50):
        raise ValueError("Use lengths 12–256 and counts 1–50")
    if not names or len(set(names)) != len(names):
        raise ValueError("Choose distinct groups")
    pools = ["".join(c for c in GROUPS[g] if c not in settings.get("exclude", ""))
             for g in names]
    if not all(pools):
        raise ValueError("An entire group was excluded")
    alphabet = "".join(pools)
    for _ in range(count):
        chars = [secrets.choice(pool) for pool in pools]
        chars.extend(secrets.choice(alphabet) for _ in range(length - len(pools)))
        secrets.SystemRandom().shuffle(chars)
        yield "".join(chars)


def analyze(settings):
    rows = []
    for index, password in enumerate(generate(settings), 1):
        rows.append({"sample": index, "characters": len(password),
                     "groups_present": [k for k, v in GROUPS.items()
                                        if set(v).intersection(password)]})
    return {"generated": len(rows), "values_saved": False, "summary": rows}
