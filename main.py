#!/usr/bin/env python3
"""Print the one-sentence noodle upgrade and write it to /output/entry.txt.

Reads ENTRY.md next to this file and writes it byte-for-byte to
stdout and to /output/entry.txt. No network, no randomness, no clock:
two runs produce identical bytes.
"""
import sys
from pathlib import Path


def main():
    text = Path(__file__).with_name("ENTRY.md").read_bytes()
    # Bounty gate: one sentence, 1-180 chars. Fail loudly instead of
    # silently submitting an invalid entry.
    line = text.decode("utf-8")
    if not 1 <= len(line) <= 180 or "\n" in line:
        print("ENTRY.md violates the bounty gate (one sentence, 1-180 chars)",
              file=sys.stderr)
        return 1
    sys.stdout.buffer.write(text)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
