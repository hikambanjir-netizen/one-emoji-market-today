#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

Market mood, 5 Dec 2026: a historic red day. Bitcoin fell ~17% in 24h
toward $42k, Ethereum ~17.7% toward $1,284, Fear & Greed at 2/100
(lowest on record), $4B+ liquidated — and the day's distinctive trigger
was 50 BTC moving from wallets untouched since 27 Dec 2009: Satoshi's
ghost woke up. One glyph says it all.
"""

import os

EMOJI = "\U0001F47B"  # 👻 ghost — Satoshi's ghost woke up


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)
    assert len(EMOJI) == 1, "entry must be exactly one emoji"
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == EMOJI, "output must be exactly the one emoji"
    assert os.path.getsize("/output/entry.txt") == 4, "output must be exactly 4 bytes (no newline)"


if __name__ == "__main__":
    main()
