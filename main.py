#!/usr/bin/env python3
"""Write the bed's one-line excuse to /output/entry.txt."""

LINE = (
    "I'm not holding you hostage, I'm load-bearing: I spent all night "
    "molding this warm dent to your exact shape, and Monday hasn't "
    "earned the collapse of our blanket fort."
)


def main() -> None:
    import os

    # Gate: one line, 1-280 chars, not only whitespace.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
