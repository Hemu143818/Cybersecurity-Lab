#!/usr/bin/env python3
"""Analyse an auth log for repeated failed logins.

Useful for spotting brute-force patterns in your own server logs.

Example:
    python tools/log_analyzer.py /var/log/auth.log --threshold 5
"""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

FAILED = re.compile(r"Failed password .*? from (\d{1,3}(?:\.\d{1,3}){3})")
ACCEPTED = re.compile(r"Accepted .*? from (\d{1,3}(?:\.\d{1,3}){3})")


def analyse(text: str) -> tuple[Counter, Counter]:
    return Counter(FAILED.findall(text)), Counter(ACCEPTED.findall(text))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("logfile")
    parser.add_argument("--threshold", type=int, default=5,
                        help="Flag IPs with at least this many failures")
    args = parser.parse_args(argv)

    text = Path(args.logfile).read_text(errors="ignore")
    failed, accepted = analyse(text)

    print(f"Failed logins: {sum(failed.values())} from {len(failed)} IP(s)")
    print(f"Successful logins: {sum(accepted.values())} from {len(accepted)} IP(s)")
    flagged = [(ip, n) for ip, n in failed.most_common() if n >= args.threshold]
    if flagged:
        print(f"\nSuspicious IPs (>= {args.threshold} failures):")
        for ip, count in flagged:
            print(f"  {ip}: {count} failed attempts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
