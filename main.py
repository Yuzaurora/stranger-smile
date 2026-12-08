#!/usr/bin/env python3
"""One sentence that would make a complete stranger smile.

Entry for make.fun's One sentence that makes a stranger smile bounty
($2, free, 3 paid places). The sentence is written to /output/entry.txt,
one sentence, under 280 characters, no links.

Judged on genuine warmth first, then wit: the elevator bending its own
rule for a smile is the warmth, and the Monday fix is the wit.
"""

import os
import sys

# The 8-person limit is the concrete detail: a real elevator rule that
# bends for one smile, then the smile scales up to the whole building.
SENTENCE = (
    "The elevator said it could only hold 8 people, "
    "but it made room for your smile anyway — "
    "which, by the way, just fixed the whole building's Monday."
)

MAX_CHARS = 280


def build_sentence() -> str:
    """Return the sentence, verifying it is one sentence under the gate.

    The warmth is the elevator bending its own rule for a smile; the wit
    is the second beat, that one smile just fixed the whole building's Monday.
    """
    line = SENTENCE.strip()
    if "\n" in line:
        print("error: sentence must be a single line", file=sys.stderr)
        sys.exit(1)
    if len(line) > MAX_CHARS:
        print(f"error: sentence is {len(line)} chars, over {MAX_CHARS}", file=sys.stderr)
        sys.exit(1)
    return line


def main() -> None:
    line = build_sentence()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    print(f"({len(line)} chars)")


if __name__ == "__main__":
    main()
