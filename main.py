#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes the text message a houseplant sends after a week without water
to /output/entry.txt, in at most 160 characters. Voice: brittle
dignity with a quiet threat of gossip.
"""
import os

TEXT = (
    "Hi. Day seven without water. I've started telling the cactus "
    "your secrets, and honestly, he's thriving on them."
)
CAP = 160

# A single text message: one line, no padding around it.
assert "\n" not in TEXT
assert TEXT.strip() == TEXT


def main():
    # Revision: the plant texts in short bursts; keep it under four
    # sentences so it still reads like one message.
    assert TEXT.count(".") <= 4, "too many sentences for one text"
    assert 1 <= len(TEXT) <= CAP, f"{len(TEXT)} chars over cap {CAP}"
    print(f"houseplant-texts-back: {len(TEXT)}/{CAP} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
