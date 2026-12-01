#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one original one-line excuse for missing the morning standup
meeting to /output/entry.txt. Deterministic: no randomness, no network,
Python standard library only.
"""

import os

ALIBI = (
    "I missed standup because a drone dropped the wrong parcel on my "
    "balcony at 8:59, a live beehive, and I spent the whole meeting "
    "negotiating with 40,000 bees."
)


def main() -> None:
    text = ALIBI.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
