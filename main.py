#!/usr/bin/env python3
"""Write one sentence: the small lie told every morning."""

import os

LINE = (
    "Tonight I'll actually go to bed early, I tell the bathroom mirror "
    "with toothpaste still on my chin, knowing my phone will be glowing "
    "in my face again at 1am."
)

assert 1 <= len(LINE) <= 240


def main() -> None:
    primary = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(primary), exist_ok=True)
        with open(primary, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        fallback_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(fallback_dir, exist_ok=True)
        with open(os.path.join(fallback_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
