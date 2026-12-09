"""Output the one-sentence debugging rule entry to /output/entry.txt.

The entry text is fixed data for the make.fun bounty; the code around it
validates the text, writes it, and verifies the write so a silent
truncation or encoding slip cannot pass unnoticed.
"""

import os
import sys

ENTRY = "If it worked yesterday and not today, you changed something \u2014 find the diff before you blame the code."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Sanity bounds for a one-sentence entry: it must exist and stay short.
MAX_ENTRY_LENGTH = 280


def validate_entry(text):
    """Check the entry before it is written; raise on any problem."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_ENTRY_LENGTH)
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return text


def write_entry(path, text):
    """Write the entry and read it back to prove the write is exact."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError as exc:
        raise OSError("failed to write %s: %s" % (path, exc)) from exc
    try:
        with open(path, "r", encoding="utf-8") as f:
            written = f.read()
    except OSError as exc:
        raise OSError("failed to read back %s: %s" % (path, exc)) from exc
    if written != text:
        raise ValueError(
            "verification failed: %s holds %r, expected %r" % (path, written, text)
        )
    return len(written)


def main():
    try:
        entry = validate_entry(ENTRY)
        size = write_entry(OUTPUT_PATH, entry)
    except (TypeError, ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (size, OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
