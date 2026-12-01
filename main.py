#!/usr/bin/env python3
"""One-Line Tech Roast entry: copy the single roast line to the output dir."""
import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.txt"
    if not source.is_file():
        print(f"error: source file missing: {source}", file=sys.stderr)
        return 1
    try:
        raw = source.read_bytes()
        text = raw.decode("utf-8-sig")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read entry.txt as UTF-8: {exc}", file=sys.stderr)
        return 1
    line = text.strip()
    if not line:
        print("error: entry.txt is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(line) <= 160):
        print(f"error: entry length {len(line)} outside gate 1-160", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
