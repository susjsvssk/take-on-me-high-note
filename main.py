#!/usr/bin/env python3
"""Entry for the make.fun one-line bounty: the song on repeat in my headphones.

Writes the entry line to /output/entry.txt and prints it.

The entry names the one song I have had on repeat in my headphones the
longest, plus the detail that keeps me pressing replay. The line is
validated before writing: it must be a single line and stay within the
competition's 200-character limit.
"""

MAX_CHARS = 200

ENTRY_LINE = (
    "My most-replayed song is Take On Me \u2014 I have heard that high note "
    "four thousand times and still flinch every time, like my ears are "
    "waiting for an apology that never comes."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str, limit: int = MAX_CHARS) -> None:
    """Check the entry line fits the competition rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > limit:
        raise ValueError(
            f"entry is {len(line)} characters, over the {limit}-character limit"
        )


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated entry line to the output file."""
    validate(line)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    write_entry(ENTRY_LINE)
    print(ENTRY_LINE)
    print(f"({len(ENTRY_LINE)} characters, limit {MAX_CHARS})")


if __name__ == "__main__":
    main()
