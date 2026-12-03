#!/usr/bin/env python3
"""Bitcoin price forecast for the close of 6 December 2026.

Writes one short forecast (<=280 chars) to /output/entry.txt.
Stdlib only. The forecast is deterministic: the price call and its
reasoning are fixed in ENTRY_TEXT below.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes 6 December 2026 at $55,000. Today's 11% flush to "
    "$52,000, the lowest since August 2024, was panic on the NSA "
    "post-quantum warning; capitulation wicks retrace about half within "
    "days. $55,000 sits under the $55,800 breakdown level. Wrong if "
    "$52,000 breaks and holds."
)


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
