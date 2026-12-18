#!/usr/bin/env python3
"""Check HTTP security headers of a website you own or are testing.

Example:
    python tools/http_headers.py https://example.com
"""

from __future__ import annotations

import argparse
import sys
import urllib.request

SECURITY_HEADERS = {
    "Strict-Transport-Security": "Forces HTTPS (HSTS)",
    "Content-Security-Policy": "Limits where scripts/styles can load from (CSP)",
    "X-Content-Type-Options": "Stops MIME-type sniffing",
    "X-Frame-Options": "Prevents clickjacking via iframes",
    "Referrer-Policy": "Controls referrer information leakage",
    "Permissions-Policy": "Limits browser features (camera, mic, etc.)",
}


def grade(headers) -> tuple[list[str], list[str]]:
    present, missing = [], []
    lowered = {key.lower() for key in headers.keys()}
    for name in SECURITY_HEADERS:
        (present if name.lower() in lowered else missing).append(name)
    return present, missing


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="URL to check, e.g. https://example.com")
    args = parser.parse_args(argv)

    request = urllib.request.Request(args.url, method="GET",
                                     headers={"User-Agent": "cybersecurity-lab"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            print(f"{args.url} -> HTTP {response.status}")
            present, missing = grade(response.headers)
    except Exception as exc:  # network / TLS errors shown plainly
        print(f"Could not fetch {args.url}: {exc}", file=sys.stderr)
        return 2

    for name in present:
        print(f"  [OK]      {name} — {SECURITY_HEADERS[name]}")
    for name in missing:
        print(f"  [MISSING] {name} — {SECURITY_HEADERS[name]}")
    print(f"Score: {len(present)}/{len(SECURITY_HEADERS)} security headers present.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
