#!/usr/bin/env python3
"""Write the one-line entry for the make.fun song-on-repeat competition."""

from pathlib import Path

LINE = (
    "'Mr. Brightside' — I replay that opening riff because for three "
    "seconds every bad decision still feels like it's about to turn "
    "into a chorus."
)


def main() -> None:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
