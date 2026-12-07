#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents (127 chars,
limit 160) to /output/entry.txt. Deterministic, no network, no input.
"""

import os

TEXT = "Your agent isn't autonomous, it's just a chatbot with a to-do list and the confidence of an intern who read one Wikipedia page."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
