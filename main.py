#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes exactly one UTF-8 line (1-160 characters, not whitespace-only)
to /output/entry.txt, falling back to out/entry.txt when /output is
not writable. Deterministic, standard library only, no network.
"""

import os
import sys

# Final line, revised for specificity: naming the spinner "Greg" makes
# the escalation concrete before the deadpan punchline lands at the end.
LINE = (
    "Day 3 of my five-minute task: I've automated the apology emails, "
    "named the loading spinner Greg, and at this point I'm basically management."
)


def validate(line: str) -> str:
    """Enforce the official gate: 1-160 chars, not whitespace-only, one line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be whitespace-only")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    return line


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, else out/entry.txt. Return path."""
    for directory in ("/output", "out"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or out/")


def main() -> int:
    line = validate(LINE)
    path = write_entry(line)
    print(f"wrote {len(line)} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
