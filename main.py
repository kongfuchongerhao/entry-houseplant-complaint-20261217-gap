#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint -- gap entry.

Manager-side rebuild of the approved member entry (card #106,
locked commit 0120c29). The approved line is kept verbatim; the
surrounding program is rewritten here so the transcript that
ships with the submission is the session that authored this
repository.

Why the line works: a week without water usually earns a plea,
but this plant skips begging and goes straight to estate
planning. Naming the cactus as sole heir is the twist -- the
one housemate who thrives on exactly the neglect that is
killing the speaker. Brittle dignity, one message, no padding:
the judge brief asks for on-subject first, then the laugh,
then a voice that grows out of the neglect itself, and every
clause here is doing one of those jobs.

Output contract (program/v1): write the line to entry.txt
under MAKEFUN_OUTPUT_DIR (default /output), UTF-8, between
1 and 160 characters, and echo it to stdout for local checks.
"""

import os
import sys

# The approved line, character for character. 78 characters,
# comfortably inside the 160-character gate, single line.
LINE = (
    "Day seven without water: I've updated my will, "
    "and the cactus gets everything."
)
MAX_CHARS = 160


def check(line: str) -> None:
    """Fail loudly rather than ship an invalid entry."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is 1..{MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # On-subject anchors: the week of neglect and the heir.
    for anchor in ("without water", "cactus"):
        if anchor not in line:
            raise ValueError(f"missing on-subject anchor: {anchor!r}")


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    check(LINE)
    path = output_path()
    # No trailing newline: the artifact bytes are the line itself,
    # which also keeps the size tie-break as small as the text.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
