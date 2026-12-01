#!/usr/bin/env python3
"""Write the one-line AI excuse entry to the make.fun output directory."""

import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.txt"

    if not source.is_file():
        print(f"error: source file not found: {source}", file=sys.stderr)
        return 1

    text = source.read_text(encoding="utf-8")
    line = text.strip()

    if not line:
        print("error: entry.txt is empty or whitespace only", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry.txt must contain a single line", file=sys.stderr)
        return 1
    # Competition gate: a single non-empty line of 1-240 characters.
    if len(line) > 240:
        print(f"error: entry is {len(line)} characters; valid range is 1-240", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
