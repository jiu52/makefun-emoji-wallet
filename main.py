"""One Emoji for Your Wallet Today.

Writes exactly one emoji expressing today's wallet state
to /output/entry.txt.

Entry: U+1FAA4 MOUSE TRAP — the wallet is a trap today.
"""

import os
import unicodedata

ENTRY = "🪤"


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
    # Belt-and-braces: forbid any combining/joining code points even
    # though len(ENTRY) == 1 already rules a sequence out, and require
    # exactly one 4-byte UTF-8 emoji code point.
    # This version's entry is exactly U+1FAA4 MOUSE TRAP.
    if ord(ENTRY) != 0x1FAA4:
        raise ValueError(f"Entry must be U+1FAA4 MOUSE TRAP, got U+{ord(ENTRY):04X}")
    if ord(ENTRY) in (0x200D, 0xFE0F) or 0x1F3FB <= ord(ENTRY) <= 0x1F3FF:
        raise ValueError("Entry must not be a ZWJ, variation selector, or skin-tone modifier")
    if len(ENTRY.encode("utf-8")) != 4:
        raise ValueError(f"Entry must be 4 bytes in UTF-8, got {len(ENTRY.encode('utf-8'))}")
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
