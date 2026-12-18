#!/usr/bin/env python3
"""DNS / IP lookup for a hostname, and reverse lookup for an IP.

Examples:
    python tools/dns_lookup.py example.com
    python tools/dns_lookup.py 8.8.8.8
"""

from __future__ import annotations

import argparse
import ipaddress
import socket
import sys


def lookup(name: str) -> list[str]:
    try:
        ipaddress.ip_address(name)
        is_ip = True
    except ValueError:
        is_ip = False

    lines: list[str] = []
    if is_ip:
        try:
            hostname, aliases, _ = socket.gethostbyaddr(name)
            lines.append(f"Reverse DNS: {hostname}")
            if aliases:
                lines.append(f"Aliases: {', '.join(aliases)}")
        except socket.herror:
            lines.append("No reverse DNS record found.")
        return lines

    infos = socket.getaddrinfo(name, None)
    addresses = sorted({info[4][0] for info in infos})
    for address in addresses:
        version = "IPv6" if ":" in address else "IPv4"
        lines.append(f"{version}: {address}")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Hostname or IP address")
    args = parser.parse_args(argv)
    try:
        for line in lookup(args.name):
            print(line)
    except socket.gaierror as exc:
        print(f"Lookup failed for {args.name}: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
