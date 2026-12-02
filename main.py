#!/usr/bin/env python3
"""Standup Alibi Sprint - make.fun entry.

Writes the one-line standup alibi to /output/entry.txt (UTF-8).

The entry: Sorry I missed standup — my alarm, my Wi-Fi and my will
to live all called in sick at the same time.
"""

import sys
from pathlib import Path

ENTRY = "Sorry I missed standup — my alarm, my Wi-Fi and my will to live all called in sick at the same time."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180


def validate_entry(text):
    """Competition gate: the entry must be 1-180 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-180 chars, got %d" % len(text))
    # No leading/trailing whitespace: a stray space would silently change the entry.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # An alibi is one complete sentence with an apology in it.
    if not text.endswith("."):
        raise ValueError("alibi must end with a full stop")
    if len(text.split()) < 5:
        raise ValueError("alibi must be at least 5 words")
    # The alibi only works if it names the meeting it missed.
    if "standup" not in text:
        raise ValueError("alibi must mention standup")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    path = write_entry(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
