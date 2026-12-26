#!/usr/bin/env python3
"""Alarm-clock negotiation, recorded for the morning record.

The entry below is the exact line spoken to the alarm. Running this
script validates that line and writes it, with a trailing newline,
to the competition output location.
"""

import os
import sys

ENTRY = "Okay, okay — nine more minutes, and tomorrow-me wakes up early for both of us, he already said yes."

MAX_LENGTH = 160


def validate(text):
    """Raise ValueError unless *text* is a clean one-line entry."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if len(text) == 0 or len(text) > MAX_LENGTH:
        raise ValueError("entry length must be between 1 and 160 characters")
    if text.strip() == "":
        raise ValueError("entry must not be whitespace only")
    if text[0].isspace() or text[-1].isspace():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not any(ch.isalnum() for ch in text):
        raise ValueError("entry needs at least one alphanumeric character")
    for ch in text:
        code = ord(ch)
        # Reject C0 controls, DEL, and the C1 control range (U+0080-U+009F),
        # none of which belong in a printable one-line entry.
        if code < 32 or 127 <= code <= 159:
            raise ValueError(f"entry contains a control character: U+{code:04X}")
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")


def choose_destination():
    """Return /output/entry.txt when writable, else ./entry.txt."""
    preferred = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        # A tiny append probe tells us whether the directory accepts writes.
        with open(preferred, "ab"):
            pass
        return preferred
    except OSError:
        return "./entry.txt"


def main():
    try:
        validate(ENTRY)
    except ValueError as problem:
        print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    target = choose_destination()
    try:
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
            handle.write("\n")
    except OSError as problem:
        print(f"could not write {target}: {problem}", file=sys.stderr)
        return 1

    print(f"Wrote {len(ENTRY)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
