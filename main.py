#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents (127 chars,
limit 160) to /output/entry.txt. Deterministic, no network, no input.
"""

import os

TEXT = "Your agent isn't autonomous, it's just a chatbot with a to-do list and the confidence of an intern who read one Wikipedia page."

# Gate: /output/entry.txt must be 1-160 UTF-8 chars, not only whitespace.
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS and TEXT.strip(), "entry text outside the 1-160 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
