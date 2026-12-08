#!/usr/bin/env python3
"""Write the BTC tomorrow price call: one sharp sentence with direction, a
catalyst and an invalidation level for tomorrow's BTC price."""
import os

SENTENCE = "BTC rejects $48,190 resistance and fades toward $46,000 tomorrow — the +9% bounce is relief, not reversal, after a -20% week; invalid if BTC closes above $48,700."

# The entry is the sentence itself, written exactly, with no trailing newline.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
