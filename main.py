#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest.

One line from a dying phone: 4,000 screenshots were never
getting sorted. The whole entry is the one text below; it stands
alone with no title, no quotation marks and no explanation.
"""
import os

# Revision pass: cut the explanatory tail so the twist is the
# last thing read; checked against the character cap twice.
# Resubmission pass 2026-12-23: rechecked the cap and the cut-off
# ending; the confession still lands in one line, and the dash
# keeps the phone dying mid-sentence.
TEXT = (
    "At 3% I confess: your 4,000 screenshots were never going to "
    "be sorted. Tell the charger I loved-"
)

# Entry cap is 141 characters including the newline.
assert len(TEXT) + 1 <= 141
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
