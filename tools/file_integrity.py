#!/usr/bin/env python3
"""File integrity checker using SHA-256 manifests.

Create a manifest of a directory, then verify later that nothing changed.

Examples:
    python tools/file_integrity.py create ./data --manifest manifest.json
    python tools/file_integrity.py verify ./data --manifest manifest.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_manifest(root: Path) -> dict[str, str]:
    return {
        str(path.relative_to(root)): sha256_of(path)
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def verify(root: Path, manifest: dict[str, str]) -> list[str]:
    problems: list[str] = []
    current = build_manifest(root)
    for name, expected in manifest.items():
        if name not in current:
            problems.append(f"MISSING  {name}")
        elif current[name] != expected:
            problems.append(f"CHANGED  {name}")
    for name in current:
        if name not in manifest:
            problems.append(f"ADDED    {name}")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["create", "verify"])
    parser.add_argument("directory")
    parser.add_argument("--manifest", default="manifest.json")
    args = parser.parse_args(argv)

    root = Path(args.directory)
    manifest_path = Path(args.manifest)
    if args.command == "create":
        manifest = build_manifest(root)
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
        print(f"Wrote {len(manifest)} entries to {manifest_path}")
        return 0

    manifest = json.loads(manifest_path.read_text())
    problems = verify(root, manifest)
    if problems:
        print("\n".join(problems))
        return 1
    print("All files match the manifest.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
