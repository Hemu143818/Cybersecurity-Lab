#!/usr/bin/env python3
"""Identify likely hash types from length and character set.

This only recognises formats; it does not crack hashes.

Example:
    python tools/hash_identifier.py 5d41402abc4b2a76b9719d911017c592
"""

from __future__ import annotations

import re
import sys

HEX_BY_LENGTH = {
    32: ["MD5", "NTLM"],
    40: ["SHA-1"],
    56: ["SHA-224"],
    64: ["SHA-256"],
    96: ["SHA-384"],
    128: ["SHA-512"],
}


def identify(value: str) -> list[str]:
    value = value.strip()
    guesses: list[str] = []
    if re.fullmatch(r"[0-9a-fA-F]+", value) and len(value) in HEX_BY_LENGTH:
        guesses.extend(HEX_BY_LENGTH[len(value)])
    if value.startswith(("$2a$", "$2b$", "$2y$")):
        guesses.append("bcrypt")
    if value.startswith("$argon2"):
        guesses.append("Argon2")
    if value.startswith("$6$"):
        guesses.append("SHA-512 crypt (Unix)")
    if value.startswith("$5$"):
        guesses.append("SHA-256 crypt (Unix)")
    return guesses


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    guesses = identify(argv[1])
    if guesses:
        print("Possible hash type(s): " + ", ".join(guesses))
    else:
        print("No common hash format matched.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
