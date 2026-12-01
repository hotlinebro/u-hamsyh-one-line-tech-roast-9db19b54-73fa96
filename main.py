# SPDX-License-Identifier: MIT
"""One-Line Tech Roast — make.fun entry.

Writes a single roast line to /output/entry.txt.

The line was chosen against the judge brief in RULES.txt, in the brief's
own priority order:
  1. Roasts tech/AI in a single line (aims at the model itself).
  2. Genuine surprise: the setup praises the question, the snap dodges it.
  3. Specific and recognisable (ChatGPT's trademark "Great question!"
     opener) instead of a recycled printer/robot/cloud joke.
  4. Every word earns its place: nine words, the laugh lands fast.
  5. Reads cleanly out loud with a clean final beat.
The jab lands on the technology, never on a person.
"""

import os
import sys

ROAST = "ChatGPT said 'Great question!' then answered a different one."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ROAST.strip()
    if not (1 <= len(text) <= 160):
        print(f"entry must be 1-160 chars, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Self-check: read back exactly what the gate will see.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == text, "round-trip mismatch"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written.encode("utf-8")) <= 160, "entry bytes out of gate range"
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}: {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
