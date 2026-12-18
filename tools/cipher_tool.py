#!/usr/bin/env python3
"""Encoding / classic-cipher helper for CTF practice.

Examples:
    python tools/cipher_tool.py base64-encode "hello"
    python tools/cipher_tool.py base64-decode "aGVsbG8="
    python tools/cipher_tool.py caesar "khoor" --shift 3 --decode
    python tools/cipher_tool.py rot13 "uryyb"
    python tools/cipher_tool.py hex-encode "hello"
"""

from __future__ import annotations

import argparse
import base64
import codecs


def caesar(text: str, shift: int) -> str:
    result = []
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)


def run(command: str, text: str, shift: int = 3, decode: bool = False) -> str:
    if command == "base64-encode":
        return base64.b64encode(text.encode()).decode()
    if command == "base64-decode":
        return base64.b64decode(text).decode(errors="replace")
    if command == "hex-encode":
        return text.encode().hex()
    if command == "hex-decode":
        return bytes.fromhex(text).decode(errors="replace")
    if command == "rot13":
        return codecs.encode(text, "rot_13")
    if command == "caesar":
        return caesar(text, -shift if decode else shift)
    raise ValueError(f"unknown command: {command}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=[
        "base64-encode", "base64-decode", "hex-encode", "hex-decode",
        "rot13", "caesar"])
    parser.add_argument("text")
    parser.add_argument("--shift", type=int, default=3)
    parser.add_argument("--decode", action="store_true",
                        help="For caesar: shift backwards")
    args = parser.parse_args(argv)
    print(run(args.command, args.text, args.shift, args.decode))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
