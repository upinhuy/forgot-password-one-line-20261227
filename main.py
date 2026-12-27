#!/usr/bin/env python3
"""Forgot Your Password Again: The One-Line Excuse.

Writes one funny one-line excuse for forgetting a password again,
with a believable personal detail, to /output/entry.txt.

The excuse: the password was the dog's birthday so it could never be
forgotten — then the dog ate the sticky note with it on, so now both
owner and dog are locked out. Setup, twist and punchline in one line.
"""

import os

ENTRY = "I set it to my dog Milo's birthday so I'd never forget it — then Milo ate the sticky note and now we're both locked out."


def main() -> None:
    # The gate is 1-140 UTF-8 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise SystemExit("entry text outside the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
