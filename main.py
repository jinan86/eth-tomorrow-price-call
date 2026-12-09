#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH call for the next trading day to
/output/entry.txt: one direction, one checkable catalyst, one exact
invalidation price. Deterministic, stdlib only, no network.
"""

import os

ENTRY = (
    "ETH falls tomorrow as it breaks the December 8 low of $1,407 "
    "after sliding 14% in a week. "
    "Wrong if ETH closes above $1,467."
)


def validate(text: str) -> None:
    """Gate: UTF-8, 1-240 chars, not only whitespace, 1-2 sentences."""
    assert 1 <= len(text) <= 240, f"length {len(text)} out of 1-240"
    assert text.strip(), "entry is only whitespace"
    sentences = [s for s in text.split(".") if s.strip()]
    assert 1 <= len(sentences) <= 2, f"{len(sentences)} sentences"
    assert "$1,407" in text and "$1,467" in text, "prices missing"


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
