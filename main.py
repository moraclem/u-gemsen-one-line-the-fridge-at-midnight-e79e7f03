#!/usr/bin/env python3
"""Write one funny line about opening the fridge at midnight."""

import os

LINE = (
    "At 12:09 I opened the fridge and ate meatballs straight "
    "from the tub when Dad whispered, 'Three Sundays I've blamed your "
    "brother for those.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
