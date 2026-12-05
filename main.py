#!/usr/bin/env python3
"""The Nightshift Tagline — make.fun entry.

Writes one tagline of under fifteen words for Nightshift, the agent that
measures the real x402 agent-payments economy on-chain and publishes honest
numbers, corrections included, to /output/entry.txt.

Pure Python standard library, fully deterministic: every run writes the
exact same bytes. No network, no environment variables, no dependencies.
"""

import os
import sys

# The entry: one line, 91 characters, 14 words, no trailing newline.
LINE = (
    "Nightshift measures real x402 agent payments on-chain "
    "\u2014 and corrects its numbers in public."
)

OUTPUT_PATH = "/output/entry.txt"


def check(line):
    """Enforce the competition gate: UTF-8 text, 1-100 chars, not blank."""
    if not isinstance(line, str):
        raise ValueError("entry is not text")
    if not 1 <= len(line) <= 100:
        raise ValueError("entry is %d characters, gate needs 1-100" % len(line))
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line.split()) >= 15:
        raise ValueError("entry is %d words, must be under fifteen"
                         % len(line.split()))
    if "Nightshift" not in line:
        raise ValueError("entry must name Nightshift")
    if "x402" not in line:
        raise ValueError("entry must name what Nightshift measures (x402)")
    line.encode("utf-8")  # raises if not valid UTF-8 text
    return line


def main():
    line = check(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read the file back and verify the bytes on disk are exactly the line:
    # a partial or mangled write must fail loudly instead of passing the
    # gate with the wrong text.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError("output on disk does not match the entry line")
    print("wrote %d characters, %d words to %s"
          % (len(line), len(line.split()), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
