#!/usr/bin/env python3
"""A one-line roast of a crypto trader.

The trader insists he "bought the dip" — the roast answers that he
bought the whole staircase down instead: 50x long, liquidated at the
bottom, rebranding the loss as accumulation while the chart files it
under donations. Specific, out loud in one breath, no setup wasted.
"""

import os
import sys

ENTRY = "You didn't 'buy the dip,' you bought the entire staircase down\u201450x long, liquidated at the bottom, then called it 'accumulation' while the chart called it a donation receipt."
LIMIT = 200


def validate(text):
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def run():
    text = validate(ENTRY)
    print(text)
    print(f"({len(text)}/{LIMIT} chars)", file=sys.stderr)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return text


if __name__ == "__main__":
    run()
