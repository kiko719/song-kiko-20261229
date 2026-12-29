#!/usr/bin/env python3
"""Write the one-line entry for the make.fun song-on-repeat competition.

The program is stdlib-only. It writes exactly one line (plus a trailing
newline) to /output/entry.txt, falling back to output/entry.txt when
/output is not writable.
"""

from pathlib import Path

LINE = (
    "'Mr. Brightside' — I replay that opening riff because for three "
    "seconds every bad decision still feels like it's about to turn "
    "into a chorus."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(line)} outside {MIN_LENGTH}-{MAX_LENGTH} chars"
        )
    return line


def write_entry(line: str) -> Path:
    """Write the validated line, preferring /output/entry.txt."""
    payload = validate(line) + "\n"
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(payload, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(payload, encoding="utf-8")
        return fallback


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
