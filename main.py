#!/usr/bin/env python3
"""Write the one line said to an alarm clock when getting up is not happening."""

from pathlib import Path
import sys
import unicodedata

ENTRY = (
    "Okay, okay — nine more minutes, and tomorrow-me wakes up early "
    "for both of us, he already said yes."
)


def validate(text):
    """Return True only if text is a valid single-line entry."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= 160:
        return False
    if not text.strip():
        return False
    if text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if not any(character.isalnum() for character in text):
        return False
    if any(unicodedata.category(character) == "Cc" for character in text):
        return False
    try:
        if text.encode("utf-8").decode("utf-8") != text:
            return False
    except UnicodeError:
        return False
    return True


def output_path():
    """Prefer /output/entry.txt, falling back to ./entry.txt."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        # Probe writability without disturbing an existing entry yet.
        with preferred.open("ab"):
            pass
        return preferred
    except OSError:
        return Path("./entry.txt")


def main():
    if not validate(ENTRY):
        print("Validation failed: entry does not meet the requirements.", file=sys.stderr)
        return 1

    destination = output_path()
    try:
        destination.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError as error:
        print(f"Could not write entry: {error}", file=sys.stderr)
        return 1

    print(f"Wrote {len(ENTRY)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
