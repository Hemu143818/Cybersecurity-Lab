#!/usr/bin/env python3
"""Offline phishing-indicator check for a URL.

This does not visit the URL. It flags common tricks used in phishing links
so you can learn to spot them.

Example:
    python tools/url_safety.py "http://192.168.1.1/login-verify"
"""

from __future__ import annotations

import argparse
import ipaddress
import re
from urllib.parse import urlparse

SUSPICIOUS_WORDS = ["login", "verify", "secure", "account", "update",
                    "confirm", "banking", "free", "prize", "urgent"]


def check(url: str) -> list[str]:
    warnings: list[str] = []
    parsed = urlparse(url if "://" in url else f"http://{url}")
    host = parsed.hostname or ""

    if parsed.scheme != "https":
        warnings.append("Not HTTPS — data is not encrypted.")
    try:
        ipaddress.ip_address(host)
        warnings.append("Host is a raw IP address, not a domain name.")
    except ValueError:
        pass
    if "@" in url.split("://", 1)[-1].split("/", 1)[0]:
        warnings.append("Contains '@' before the host — classic phishing trick.")
    if host.startswith("xn--") or ".xn--" in host:
        warnings.append("Punycode domain — may imitate a real brand name.")
    if host.count("-") >= 3:
        warnings.append("Many hyphens in the domain.")
    if len(url) > 75:
        warnings.append("Unusually long URL.")
    found = [word for word in SUSPICIOUS_WORDS
             if re.search(rf"\b{word}\b", url.lower())]
    if len(found) >= 2:
        warnings.append(f"Pressure/trust words in URL: {', '.join(found)}.")
    if parsed.port and parsed.port not in (80, 443):
        warnings.append(f"Unusual port: {parsed.port}.")
    return warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    args = parser.parse_args(argv)

    warnings = check(args.url)
    if not warnings:
        print("No obvious phishing indicators found. Still verify the sender.")
        return 0
    print(f"{len(warnings)} warning sign(s):")
    for warning in warnings:
        print(f"  - {warning}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
