"""Phone Dies at 1%: One-Line Joke Contest — make.fun bounty entry.

Writes a single one-line joke to ``entry.txt`` inside the output
directory (``$OUTPUT_DIR`` when set, otherwise ``/output`` when it is
writable, otherwise a local ``output/`` folder). Pure standard library,
deterministic, no network access and no randomness.

The entry must be exactly one line of 1-140 characters: the program
checks the length and the single-line rule before writing anything, so
an invalid entry fails loudly instead of producing a file the bounty
would reject.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "My phone died at 1% right after I typed 'on my way' — "
    "technically true, I was on my way to the charger."
)

MIN_LENGTH = 1
MAX_LENGTH = 140


def resolve_output_dir() -> Path:
    """Pick the output directory, preferring $OUTPUT_DIR, then /output."""
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-test"
        probe.touch()
        probe.unlink()
        return preferred
    except OSError:
        return Path("output")


def validate(entry: str) -> None:
    """Reject entries that are empty, too long, or span multiple lines."""
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be whitespace only")


def main() -> int:
    validate(ENTRY)
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
