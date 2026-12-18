#!/usr/bin/env python3
"""TCP connect port scanner for lab use.

Only scan hosts you own or have explicit permission to test.

Examples:
    python tools/port_scanner.py 127.0.0.1
    python tools/port_scanner.py 127.0.0.1 --ports 22,80,443 --timeout 0.5
"""

from __future__ import annotations

import argparse
import socket
import sys
from concurrent.futures import ThreadPoolExecutor

COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 5432, 8080]


def scan_port(host: str, port: int, timeout: float) -> tuple[int, bool]:
    """Return (port, is_open) using a TCP connect attempt."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return port, sock.connect_ex((host, port)) == 0


def parse_ports(text: str) -> list[int]:
    ports: list[int] = []
    for part in text.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start, end = part.split("-", 1)
            ports.extend(range(int(start), int(end) + 1))
        else:
            ports.append(int(part))
    invalid = [p for p in ports if not 1 <= p <= 65535]
    if invalid:
        raise argparse.ArgumentTypeError(f"ports out of range: {invalid}")
    return sorted(set(ports))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", help="Host you own / are authorised to test")
    parser.add_argument("--ports", type=parse_ports, default=COMMON_PORTS,
                        help="Comma list or range, e.g. 22,80,8000-8010")
    parser.add_argument("--timeout", type=float, default=1.0)
    parser.add_argument("--workers", type=int, default=50)
    args = parser.parse_args(argv)

    try:
        ip = socket.gethostbyname(args.host)
    except socket.gaierror as exc:
        print(f"Cannot resolve {args.host}: {exc}", file=sys.stderr)
        return 2

    print(f"Scanning {args.host} ({ip}) — {len(args.ports)} ports")
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = pool.map(lambda p: scan_port(ip, p, args.timeout), args.ports)
        open_ports = [port for port, is_open in results if is_open]

    for port in open_ports:
        try:
            service = socket.getservbyport(port)
        except OSError:
            service = "unknown"
        print(f"  {port:>5}/tcp  open  {service}")
    print(f"Done: {len(open_ports)} open port(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
