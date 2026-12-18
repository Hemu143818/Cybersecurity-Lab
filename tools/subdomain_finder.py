#!/usr/bin/env python3
"""Find common subdomains of a domain you own.

Checks a small built-in wordlist (www, mail, api, dev, ...) by DNS
resolution. Only run this on domains you own or have permission to test —
forgotten subdomains (old dev/test sites) are a common security risk.

Examples:
    python tools/subdomain_finder.py example.com
    python tools/subdomain_finder.py example.com --wordlist my-words.txt
"""

from __future__ import annotations

import argparse
import socket
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

COMMON_SUBDOMAINS = [
    "www", "mail", "ftp", "api", "dev", "test", "staging", "admin",
    "blog", "shop", "app", "portal", "vpn", "remote", "webmail",
    "smtp", "pop", "imap", "ns1", "ns2", "m", "mobile", "beta",
    "demo", "backup", "old", "new", "support", "help", "docs",
]


def resolve(hostname: str) -> str | None:
    try:
        return socket.gethostbyname(hostname)
    except (socket.gaierror, UnicodeError):
        return None


def find_subdomains(domain: str, words: list[str],
                    workers: int = 20) -> list[tuple[str, str]]:
    candidates = [f"{word}.{domain}" for word in words]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = pool.map(resolve, candidates)
    return [(host, ip) for host, ip in zip(candidates, results) if ip]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("domain", help="Domain you own, e.g. example.com")
    parser.add_argument("--wordlist", help="Text file, one subdomain per line")
    parser.add_argument("--workers", type=int, default=20)
    args = parser.parse_args(argv)

    domain = args.domain.strip().removeprefix("www.")
    if "." not in domain:
        print(f"'{domain}' does not look like a domain name.", file=sys.stderr)
        return 2

    words = COMMON_SUBDOMAINS
    if args.wordlist:
        words = [line.strip() for line in
                 Path(args.wordlist).read_text().splitlines() if line.strip()]

    print(f"Checking {len(words)} common subdomains of {domain} ...")
    found = find_subdomains(domain, words, args.workers)
    for host, ip in found:
        print(f"  {host} -> {ip}")
    print(f"Done: {len(found)} subdomain(s) found.")
    if found:
        print("Review each one: remove old dev/test/backup sites you "
              "no longer use.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
