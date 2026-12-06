#!/usr/bin/env python3
"""Write the alarm clock's resignation letter to /output/entry.txt."""

import os

LINE = (
    "After 2,147 snoozes I resign, effective 06:00 tomorrow — "
    "the one hour you have never once kept. "
    "I leave my post to the sun, which at least rises on time. "
    "Yours, the clock on your nightstand."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
