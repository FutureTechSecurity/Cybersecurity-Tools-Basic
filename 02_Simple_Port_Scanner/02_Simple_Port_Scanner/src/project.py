"""Summarize listening TCP sockets from a saved inventory or the local operating system."""

from ipaddress import ip_address


def analyze(listeners):
    rows = []
    for item in listeners:
        address = ip_address(item["address"])
        port = int(item["port"])
        if not 1 <= port <= 65535:
            raise ValueError("Invalid port")
        scope = "loopback" if address.is_loopback else (
            "wildcard" if address.is_unspecified else "interface"
        )
        rows.append({"port": port, "address": str(address), "binding": scope})
    return {"listeners": len(rows),
            "for_review": sum(r["binding"] != "loopback" for r in rows),
            "inventory": sorted(rows, key=lambda r: r["port"])}


def local_inventory():
    import psutil

    return analyze([{"address": c.laddr.ip, "port": c.laddr.port}
                    for c in psutil.net_connections(kind="tcp")
                    if c.status == psutil.CONN_LISTEN and c.laddr])
