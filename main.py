#!/usr/bin/env python3
"""Write the bounty entry to /output/entry.txt.

The output is deterministic: one UTF-8 line, no trailing newline, and no
content beyond the fixed entry text below.
"""

import os
import sys

# Configuration -------------------------------------------------------------

# Judge calibration: 161 characters, under the 199-character limit.
ENTRY_TEXT = (
    "★★☆☆☆ Two stars for the 2 a.m. $86 sneaker drop, a meditation app "
    "unopened since March, and calling me empty while I'm still holding "
    "his $3.17 and every receipt."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


# Validation ----------------------------------------------------------------

def validate_entry(text, max_chars=MAX_CHARS):
    """Return the entry text or raise ValueError if it breaks the rules."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > max_chars:
        raise ValueError(f"entry exceeds {max_chars} chars: {len(text)}")
    return text


# Output --------------------------------------------------------------------

def write_entry(path=OUTPUT_PATH, text=ENTRY_TEXT):
    """Create the output directory and write the entry without a newline."""
    validated = validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated)
    return validated


# Entry point ---------------------------------------------------------------

def main():
    try:
        write_entry()
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
