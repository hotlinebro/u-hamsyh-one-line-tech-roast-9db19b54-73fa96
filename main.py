#!/usr/bin/env python3
"""One-Line Tech Roast entry.

Writes a single-line roast of tech/AI to /output/entry.txt.

The roast: ChatGPT greets every question with cheerful praise, then
answers a question nobody asked -- a jab at the model itself, specific
and recognisable, with the snap landing on "a different one".
"""

import os
import sys

ENTRY = "ChatGPT said 'Great question!' then answered a different one."


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Self-check: the gate wants UTF-8 text of 1..160 chars, not only
    # whitespace, exactly one line.
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        print(f"entry length {len(text)} outside 1..160", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if "  " in text or text != text.strip():
        print("entry has double spaces or stray whitespace", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Round-trip verification: read it back and confirm what we wrote.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text + "\n":
        print("round-trip mismatch", file=sys.stderr)
        return 1
    if os.path.getsize(path) != len((text + "\n").encode("utf-8")):
        print("byte-size mismatch", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
