#!/usr/bin/env python3
"""One reply that ends any group-chat argument.

The joke is a mock-official ruling: the next person to type inherits
three concrete, escalating penalties -- hosting Christmas for 17,
paying an oddly exact $214.63 dinner split, and explaining Bitcoin
to Dad. Nobody wants any of those, so the thread goes silent.
Deterministic: the same entry is written on every run.
"""

import os
import sys

# The entry: 142 characters, 22 words (gate: 1-280 chars, <=25 words).
ENTRY = (
    "Ruling: whoever types next hosts Christmas for 17, pays the "
    "$214.63 dinner split, and explains Bitcoin to Dad. "
    "Court adjourned; choose wisely."
)

MAX_CHARS = 280
MAX_WORDS = 25


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts outside the gate."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate is {MAX_CHARS}")
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, limit is {MAX_WORDS}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")  # must be valid UTF-8 text


def output_path() -> str:
    """Where the harness expects the entry; /output when present."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    # Deterministic print so a human run shows exactly what was written.
    print(ENTRY)
    print(f"({len(ENTRY)} chars, {len(ENTRY.split())} words -> {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
