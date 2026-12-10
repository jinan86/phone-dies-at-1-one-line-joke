#!/usr/bin/env python3
"""Write the one-line joke entry to /output/entry.txt (or local output/)."""

import hashlib
import os
import sys

ENTRY = "My phone died at 1% right after I typed 'on my way' — technically true, I was on my way to the charger."


def validate_entry(entry: str) -> None:
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not entry.strip():
        raise ValueError("entry must not be whitespace only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("probe")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def verify_written(path: str, expected: str) -> None:
    """Re-read the written file and confirm it matches the entry exactly."""
    with open(path, "r", encoding="utf-8", newline="") as fh:
        content = fh.read()
    if content != expected + "\n":
        raise ValueError(f"written content in {path} does not match entry")
    if len(content.rstrip("\n")) != len(expected):
        raise ValueError("written entry length mismatch")


def main() -> int:
    validate_entry(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    verify_written(path, ENTRY)
    with open(path, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    print(f"wrote {path} ({len(ENTRY)} chars) sha256={digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
