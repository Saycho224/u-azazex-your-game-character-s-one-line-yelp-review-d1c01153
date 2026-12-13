#!/usr/bin/env python3
"""Write the one-line Yelp review entry for make.fun."""
import os
from pathlib import Path

ENTRY = "★★☆☆☆ He hoards 99 potions for a boss he'll fight 'later,' then sends me barefoot into the lava to save them for the sequel."


def validate(text: str, source: str) -> None:
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"{source}: length {len(text)} outside 1-199")
    if "\n" in text or "\r" in text:
        raise SystemExit(f"{source}: must be exactly one line")
    if text != text.strip():
        raise SystemExit(f"{source}: leading/trailing whitespace not allowed")


def main() -> None:
    validate(ENTRY, "embedded entry")
    # Cross-check the committed entry.txt beside this script, if present,
    # so the repo copy can never silently drift from what gets written.
    sibling = Path(__file__).resolve().parent / "entry.txt"
    if sibling.is_file():
        committed = sibling.read_bytes()
        if committed != ENTRY.encode("utf-8"):
            raise SystemExit("entry.txt beside main.py does not match embedded entry")
        validate(committed.decode("utf-8"), "entry.txt")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(ENTRY.encode("utf-8"))
    # Read back and verify byte-for-byte (also catches a stray newline).
    if target.read_bytes() != ENTRY.encode("utf-8"):
        raise SystemExit("written entry.txt failed byte-identical read-back")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
