#!/usr/bin/env python3
"""Write the one-line gold-or-Bitcoin entry to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Bitcoin: at $43.6k after a 28% weekly crash, fixed supply plus a "
    "panic-priced entry beats gold's safety premium by Dec 2027."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        raise ValueError(f"entry must be one line of 1-140 characters, got {len(LINE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
