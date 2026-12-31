"""Check a batch of web addresses for misleading host names, redirects and other visible warning signs."""

from ipaddress import ip_address
from urllib.parse import urlsplit, parse_qs

SHORT = {"bit.ly", "tinyurl.com", "t.co", "short.test"}


def inspect_url(value):
    parsed = urlsplit(value)
    host = (parsed.hostname or "").lower().rstrip(".")
    flags = []
    if parsed.scheme not in {"http", "https"} or not host:
        flags.append("Non-web or incomplete address")
    if parsed.scheme == "http":
        flags.append("Plain HTTP")
    if parsed.username is not None:
        flags.append("User information in address")
    if host in SHORT:
        flags.append("Short link")
    if "xn--" in host or not host.isascii():
        flags.append("Internationalized name, verify spelling")
    try:
        ip_address(host)
    except ValueError:
        pass
    else:
        flags.append("Numeric host")
    if set(parse_qs(parsed.query)) & {"redirect", "next", "url", "return_to"}:
        flags.append("Destination parameter")
    if len(host.split(".")) > 5 or len(value) > 150:
        flags.append("Unusually long address")
    return {"host": host or "(none)", "review": bool(flags), "signals": flags}


def analyze(urls):
    rows = [{"line": i, **inspect_url(url)} for i, url in enumerate(urls, 1)]
    return {"links": len(rows), "review": sum(r["review"] for r in rows), "links_checked": rows}
