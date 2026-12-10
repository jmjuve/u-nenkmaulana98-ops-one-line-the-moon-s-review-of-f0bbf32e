#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes ONE line (at most 140 characters) in the voice of the Moon,
reviewing Earth after four billion years, to /output/entry.txt.

The line: four billion years of pulling the tides, and the only time
everyone on Earth looks up together is when the Moon steps in front
of the Sun -- an eclipse, the one act only the Moon can do.
"""
import os

LINE = (
    "Four billion years I pulled your tides, and the only time you all "
    "look up together is when I step in front of the Sun."
)


def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry is {len(LINE)} characters, gate is 1-140")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the graded artifact must be exactly
    # the validated line, with no trailing newline or extra bytes, so a
    # partial or interrupted write can never ship a wrong artifact.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the validated line")


if __name__ == "__main__":
    main()
