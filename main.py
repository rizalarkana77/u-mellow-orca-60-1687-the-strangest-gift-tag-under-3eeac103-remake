#!/usr/bin/env python3
"""Gift-tag entry: the tag is the gift; the scarf is its envelope.

Why this line, beat by beat:
1. "in Dad's best handwriting" promises a story before the gift
   is even named, and anyone who has seen Dad's handwriting
   already knows the effort that phrase implies.
2. Forty practice copies of "I love you" is the whole romance
   in one number: specific, countable, and quietly funny,
   because the practice sheet is longer than the tag itself.
3. The scarf, the most ordinary present under the tree, is
   demoted to packaging. The familiar gift is reframed as the
   envelope and the tag as the letter, which is the twist the
   brief asks for, delivered in the final five words.

The program joins the three beats, refuses to write anything
that breaks the gate (one line, 1 to 120 characters, no stray
whitespace), and writes entry.txt atomically with a read-back
check so a truncated write can never pass silently.
"""

import os
import sys
import tempfile

GATE_MAX = 120
ENTRY_NAME = "entry.txt"

BEATS = (
    "To Mom, in Dad's best handwriting:",
    "he practiced 'I love you' 40 times for this tag.",
    "The scarf is merely the envelope.",
)


def compose(beats=BEATS):
    """Join the beats into the single line the tag carries."""
    return " ".join(beats)


def gate_problems(line):
    """Return every way `line` would fail the 1..120 gate."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if line != line.strip():
        problems.append("line has leading/trailing whitespace")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        problems.append("line is not a single plain line")
    if len(line) > GATE_MAX:
        problems.append(f"line is {len(line)} chars, gate is {GATE_MAX}")
    if "  " in line:
        problems.append("line contains a double space")
    return problems


def resolve_output_dir():
    """MAKEFUN_OUTPUT_DIR when set, else the sandbox /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen or "/output"


def write_entry(folder, line):
    """Write entry.txt atomically, then read it back and compare."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, ENTRY_NAME)
    payload = line + "\n"
    fd, staging = tempfile.mkstemp(dir=folder, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
        os.replace(staging, target)
    except BaseException:
        if os.path.exists(staging):
            os.unlink(staging)
        raise
    with open(target, encoding="utf-8") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError(f"read-back mismatch: {written!r} != {payload!r}")
    return target


def main():
    line = compose()
    problems = gate_problems(line)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        return 1
    path = write_entry(resolve_output_dir(), line)
    print(f"entry.txt: {len(line)}/{GATE_MAX} chars -> {path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
