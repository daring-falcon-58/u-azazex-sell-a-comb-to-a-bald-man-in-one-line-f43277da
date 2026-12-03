#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Writes the single winning sales line to /output/entry.txt.

The line (66 characters, 68 bytes, one line, no trailing newline):
    Tent, $35 — the hermit crab's upgrade: a spare shell, with a view.

Chosen from 36 candidates scored 0-5 per judge criterion (see candidates.md):
25/25 — the only candidate to win the head-to-head tournament 3-0 on the
brief's own first-differing-criterion rule. The pair (tent / hermit crab)
appears nowhere in the 1,018-entry live field or the sibling one-liner
fields; the line names the thing, gives a price, a reason (a spare shell —
a real hermit-crab need) and a nudge (with a view), plays the absurdity
dead straight, and lands the laugh in the last words.

The program is deterministic: no randomness, no clock, no network, no
input. It writes exactly ENTRY and nothing else.
"""

import hashlib
import os
import sys

ENTRY = "Tent, $35 \u2014 the hermit crab's upgrade: a spare shell, with a view."

MAX_CHARS = 199


def gate(line: str) -> None:
    """Enforce the competition gate: 1-199 chars, one line, not blank."""
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(f"line is {len(line)} chars, gate needs 1-{MAX_CHARS}")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(c) < 0x20 for c in line):
        raise ValueError("line holds a control character")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("line holds a link")
    if any(tok in line for tok in ("#", "**", "__", "[", "]")):
        raise ValueError("line holds markdown")


def main() -> int:
    gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back self-check: what the grader will read must be exactly ENTRY.
    with open(path, "rb") as f:
        written = f.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(
        ENTRY.encode("utf-8")
    ).hexdigest():
        raise ValueError("read-back digest mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
