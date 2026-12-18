#!/usr/bin/env python3
"""Check a site's TLS certificate expiry and issuer.

Example:
    python tools/ssl_checker.py example.com
"""

from __future__ import annotations

import argparse
import socket
import ssl
import sys
from datetime import datetime, timezone


def days_until(not_after: str) -> int:
    expiry = datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z")
    expiry = expiry.replace(tzinfo=timezone.utc)
    return (expiry - datetime.now(timezone.utc)).days


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host")
    parser.add_argument("--port", type=int, default=443)
    args = parser.parse_args(argv)

    context = ssl.create_default_context()
    try:
        with socket.create_connection((args.host, args.port), timeout=10) as sock:
            with context.wrap_socket(sock, server_hostname=args.host) as tls:
                cert = tls.getpeercert()
                print(f"Host: {args.host}:{args.port}")
                print(f"TLS version: {tls.version()}")
    except Exception as exc:
        print(f"Could not connect to {args.host}:{args.port}: {exc}", file=sys.stderr)
        return 2

    issuer = dict(item[0] for item in cert.get("issuer", []))
    subject = dict(item[0] for item in cert.get("subject", []))
    print(f"Subject: {subject.get('commonName', 'unknown')}")
    print(f"Issuer: {issuer.get('organizationName', issuer.get('commonName', 'unknown'))}")
    print(f"Valid from: {cert.get('notBefore')}")
    print(f"Valid until: {cert.get('notAfter')}")
    remaining = days_until(cert["notAfter"])
    print(f"Days remaining: {remaining}")
    if remaining < 0:
        print("WARNING: certificate has expired!")
    elif remaining < 30:
        print("WARNING: certificate expires soon — renew it.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
