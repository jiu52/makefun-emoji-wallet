"""One Emoji for Your Wallet Today.

Writes exactly one emoji expressing today's wallet state
to /output/entry.txt.

Entry: U+1F4B8 MONEY WITH WINGS — the wallet flying away.
"""

import os
import unicodedata

ENTRY = "💸"


def main():
    # Exactly one Unicode code point, and it must be an emoji
    # (a single grapheme as the bounty expects — no ZWJ sequence,
    # no variation selector, no skin-tone modifier).
    if len(ENTRY) != 1:
        raise ValueError(f"Entry must be exactly one character, got {len(ENTRY)}")
    if ENTRY.isspace() or not ENTRY.strip():
        raise ValueError("Entry must not be whitespace")
    if unicodedata.category(ENTRY)[0] not in ("S",):
        raise ValueError(f"Entry must be a symbol/emoji, got {unicodedata.category(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Round-trip check: what we wrote is exactly the one emoji + newline.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise ValueError(f"Written entry mismatch: {written!r}")


if __name__ == "__main__":
    main()
