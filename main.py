#!/usr/bin/env python3
"""The Funniest Deadline Excuse -- make.fun entry.

Writes a single funny excuse for missing a deadline (95 characters,
within the 120-character limit) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR). Deterministic: no network, no randomness,
no clock.
"""
import os

ENTRY_TEXT = "My laptop died at 11:58, my backup died at 11:59, and my dog ate the charger out of solidarity."
assert len(ENTRY_TEXT) <= 120, "entry exceeds 120 characters"
# Why this line: two timestamps a minute apart make it sound like a real
# person recounting a genuinely cursed evening, and the dog eating the
# charger "out of solidarity" lands the joke -- the dog is on the
# deadline's side, not yours. Concrete, spoken, and not the excuse
# everyone has heard a hundred times.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
