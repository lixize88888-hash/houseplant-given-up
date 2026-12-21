#!/usr/bin/env python3
"""Houseplant Given Up — one line from a houseplant that has given up."""
import os
from pathlib import Path

LINE = "I quit reaching for the sun; now I lean toward the Wi-Fi, droop professionally, and wait for pity-watering."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
