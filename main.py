#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one single emoji to /output/entry.txt: the low-battery
emoji, the wallet drained to 0% after Bitcoin's 11% flush on 3 Dec 2026.
One character, no words, no punctuation, no trailing newline.
"""

import os
import unicodedata

# U+1FAAB LOW BATTERY: the wallet is at 0% — drained, not dead, but
# with nothing left to spend. Every phone user reads it instantly.
ENTRY = "\U0001faab"


def main():
    assert len(ENTRY) == 1, f"must be exactly one character, got {len(ENTRY)}"
    assert ENTRY == "\U0001faab", "must be exactly the low-battery emoji"
    # U+1FAAB is a Symbol, other (So) presentation emoji: one visible
    # pictograph, 4 bytes of UTF-8, no variation selector, no joiner.
    assert unicodedata.category(ENTRY) == "So", "must be a symbol emoji"
    assert len(ENTRY.encode("utf-8")) == 4, "must be one 4-byte emoji"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
