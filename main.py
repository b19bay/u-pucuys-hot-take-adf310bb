#!/usr/bin/env python3
"""Hot Take — one unhedged sentence stating a controversial but true take
on AI coding agents.

Writes the entry line to <output>/entry.txt. The take names a practice
(the agent never running the code it writes) and lands on the irony of
its confidence: it explains the bug like a senior who never read the
stack trace. No invented exact figures — the specifics are qualitative
("never run a line", "never read the stack trace"), not a fabricated
count, so the claim survives a second look.
"""
import os

ENTRY = "Your coding agent has never run a line it writes, and when it breaks, it explains the bug with the confidence of a senior who never read the stack trace."

MAX_CHARS = 199


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    line = ENTRY.strip()
    if not line or len(line) > MAX_CHARS:
        raise SystemExit("entry out of gate")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
