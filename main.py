#!/usr/bin/env python3
"""Write the One-Line Memecoin Pitch entry to $OUTPUT_DIR/entry.txt."""

import os

ENTRY = "SPAREKEY ($KEY): the spare key to the wallet whose password you already forgot \u2014 your fortune is definitely in there, and you will never, ever get it out."


def validate(text):
    """Check the bounty gate: UTF-8, 1-160 chars, single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
