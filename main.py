#!/usr/bin/env python3
"""One Line, 2027 — writes a single bold 2027 prediction to /output/entry.txt.

Standard library only. The entry is one sentence, at most 200 characters,
validated before it is written and verified by reading the file back.
"""

import hashlib
import os
import sys

# The entry line, re-derived on revision: one bold, specific 2027 call.
# Bitcoin to a round number ($250,000), gold framed by its five-thousand-year
# history, and the twist that the challenger is a spreadsheet — code, not metal.
ENTRY = "In 2027 Bitcoin tops $250,000 while gold, five thousand years of shine, gets outshone by a spreadsheet that never sleeps and never apologises."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Enforce the bounty gate: a single non-blank line of 1-200 chars."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > MAX_CHARS:
        return "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS)
    if text.count(".") != 1 or not text.endswith("."):
        return "entry must be exactly one sentence"
    return None


def main():
    problem = validate(ENTRY)
    if problem is not None:
        print("invalid entry: %s" % problem, file=sys.stderr)
        sys.exit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read the file back and confirm it holds exactly the entry line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("written file does not match the entry line", file=sys.stderr)
        sys.exit(1)
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print("wrote %s: %d chars, sha256 %s" % (OUTPUT_PATH, len(written), digest),
          file=sys.stderr)


if __name__ == "__main__":
    main()
