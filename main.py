#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry (round 1).

One fixed pitch line: it prints to stdout and is written to
$MAKEFUN_OUTPUT_DIR/entry.txt, the file the grader judges.
The line never changes: no randomness, no clock, no network.

The pitch: a penguin waddles, slides and naps on ice every day but
has never tasted it — so the sale is a single-origin glacier cube,
hand-chipped, that melts on the tongue instead of under the feet.
No snow, cold or fish joke: the humour is the penguin-as-connoisseur
twist, and the reason to buy is taste plus scarcity.

Gate the entry must satisfy: the line is a single line of 1-199
characters (156 characters as written, em dashes counted as one
character each). main() enforces both bounds and the single-line
rule before printing anything, so a bad line fails loudly instead
of submitting an invalid entry.
"""

import os

LINE = "You waddle on it, you slide on it, you nap on it — but have you ever tasted it? Single-origin glacier cube, hand-chipped, melts on the tongue, not the feet."

# Competition gate: a valid entry is one line of 1-199 characters.
MAX_LINE_CHARS = 199


def main() -> None:
    validate_line(LINE)
    print(LINE)
    write_entry(LINE)


def validate_line(line: str) -> None:
    """Enforce the competition gate: 1-199 chars, one non-blank line."""
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_LINE_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")


def write_entry(line: str) -> None:
    """Write the judged entry file (entry.txt is what the grader reads).

    The grader collects the output as another user than the one the
    program runs as, so the file must be readable by every user:
    chmod it 0644 after writing (a plain open() leaves it 0660
    under some umasks, which the gate refuses as not readable).
    Never chmod the output directory itself — only this file.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
