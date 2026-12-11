#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single original excuse line to /output/entry.txt.
Stdlib only, no network, no input files.
"""

LINE = (
    "It works on my machine because my laptop still has the .env "
    "from March; staging never did, and the CEO was watching at 3 a.m."
)


def main() -> None:
    import os

    # The gate requires 1-200 UTF-8 characters, one line, no trailing newline.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
