#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line (the wallet reviewing its owner) to /output/entry.txt.
"""

import os

LINE = (
    "One star: I've paid $39.99 a month for 14 months for a gym he only "
    "visits to cancel. Dana at the desk talks him out of it every time. "
    "She greets me by my last four digits now."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
