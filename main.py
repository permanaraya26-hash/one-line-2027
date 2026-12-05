#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

# Final pick (see NOTES.md): two concrete anchors — a $250,000 price
# threshold AND a 50% share of crypto trading — all three required words
# explicit, falsifiable ratio, fresh angle: humans become the minority
# in their own market. Tightened from draft 1 (dropped the $10B fund,
# which was a second number doing the same job as the ratio).
LINE = (
    "In 2027 Bitcoin tops $250,000 while AI agents execute half of all "
    "crypto trades \u2014 the year's best trader won't be human."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, must be 1-180"
    assert text == text.strip() and "\n" not in text, "must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
