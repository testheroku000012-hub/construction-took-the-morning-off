"""Two Hours Late, One Perfect Excuse entry.

Writes one short text message to /output/entry.txt.
The angle: the construction next door was the real alarm clock,
and today it took the morning off.
"""

import os

LINE = (
    "Sorry, two hours late. The construction next door finally took "
    "a morning off, and apparently so did my entire body. On my way."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError("entry line must be 1-180 characters")
    if len(LINE.split()) > 25:
        raise ValueError("entry line must be at most 25 words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
