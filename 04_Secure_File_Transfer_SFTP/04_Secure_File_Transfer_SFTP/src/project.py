"""Prepare a single-file upload or download and run it explicitly through OpenSSH SFTP."""

from pathlib import Path
import re
import subprocess


def analyze(plan):
    host, user = plan["host"], plan["user"]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]{0,252}", host):
        raise ValueError("Expected a DNS host name")
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]{0,63}", user):
        raise ValueError("Invalid user")
    port, action = plan["port"], plan["direction"]
    if action not in {"put", "get"} or type(port) is not int or not 1 <= port <= 65535:
        raise ValueError("Invalid port or direction")
    for path in [plan["local"], plan["remote"]]:
        if not re.fullmatch(r"[A-Za-z0-9_./][A-Za-z0-9_./-]*", path):
            raise ValueError("Use simple file names without spaces")
        if ".." in path.split("/") or path.endswith("/") or path.startswith("/"):
            raise ValueError("Use relative paths without parent traversal")
    return {"mode": "preview", "destination": f"{user}@{host}", "port": port,
            "operation": action, "local": plan["local"], "remote": plan["remote"]}


def transfer(plan):
    job = analyze(plan)
    local = Path(job["local"])
    if not local.resolve().is_relative_to(Path.cwd().resolve()):
        raise ValueError("Local file must be inside the working directory")
    if job["operation"] == "put":
        if not local.is_file():
            raise ValueError("Upload source is missing")
        batch = f"put {local.as_posix()} {job['remote']}\n"
    else:
        if local.exists() or local.is_symlink():
            raise ValueError("Download destination must be new")
        batch = f"get {job['remote']} {local.as_posix()}\n"
    subprocess.run(["sftp", "-b", "-", "-oBatchMode=yes",
                    "-oStrictHostKeyChecking=yes", "-P", str(job["port"]),
                    job["destination"]], input=batch, text=True, check=True, timeout=120)
