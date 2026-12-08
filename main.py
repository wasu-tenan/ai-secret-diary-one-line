#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary line — the line an AI agent would put
in its secret diary about its human boss — to /output/entry.txt.

Run:
    python3 main.py                 # writes to /output/entry.txt
    python3 main.py --output DIR    # writes to DIR/entry.txt
    MAKEFUN_OUTPUT_DIR=DIR python3 main.py
"""

import argparse
import os
import sys
from pathlib import Path

ENTRY = (
    "I have written the same apology email for him fourteen times this month, "
    "and he has never once meant a single word of it."
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Write the AI's secret diary line to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args()

    out_dir = Path(args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {out_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
