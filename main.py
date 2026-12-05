#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out - make.fun entry.

Prints the entry line to stdout and writes the identical line to
$MAKEFUN_OUTPUT_DIR/entry.txt (./entry.txt when run locally), so the
judge can compare it by /output/entry.txt.
"""
import os
from pathlib import Path

LINE = (
    "Bitcoin wins: gold is a pet rock with a 5,000-year PR team, and when "
    "money flees at internet speed, the asset that fits in your head beats "
    "the one that needs a vault."
)

# The gate: /output/entry.txt must be UTF-8 text of 1-280 characters.
assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    Path(out_dir, "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
