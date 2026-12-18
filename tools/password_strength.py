#!/usr/bin/env python3
"""Password strength checker (entropy estimate + policy checks).

The password is read locally and never sent anywhere.

Example:
    python tools/password_strength.py
"""

from __future__ import annotations

import getpass
import math
import re

COMMON = {"password", "123456", "qwerty", "letmein", "admin", "welcome"}


def entropy_bits(password: str) -> float:
    pool = 0
    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"\d", password):
        pool += 10
    if re.search(r"[^A-Za-z0-9]", password):
        pool += 33
    if pool == 0:
        return 0.0
    return len(password) * math.log2(pool)


def assess(password: str) -> tuple[str, list[str]]:
    tips: list[str] = []
    if len(password) < 12:
        tips.append("Use at least 12 characters (a passphrase is best).")
    if not re.search(r"[A-Z]", password):
        tips.append("Add an uppercase letter.")
    if not re.search(r"[a-z]", password):
        tips.append("Add a lowercase letter.")
    if not re.search(r"\d", password):
        tips.append("Add a digit.")
    if not re.search(r"[^A-Za-z0-9]", password):
        tips.append("Add a symbol.")
    if password.lower() in COMMON:
        tips.append("This is a commonly used password — change it.")

    bits = entropy_bits(password)
    if password.lower() in COMMON or bits < 40:
        label = "weak"
    elif bits < 60:
        label = "fair"
    elif bits < 80:
        label = "strong"
    else:
        label = "excellent"
    return label, tips


def main() -> int:
    password = getpass.getpass("Password to check (input hidden): ")
    label, tips = assess(password)
    print(f"Strength: {label} (~{entropy_bits(password):.0f} bits of entropy)")
    for tip in tips:
        print(f"  - {tip}")
    if not tips:
        print("  Looks good. Use a unique password + MFA everywhere.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
