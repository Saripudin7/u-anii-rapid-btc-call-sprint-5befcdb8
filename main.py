#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes one sharp Bitcoin price call.

Call (calibrated 5 Dec 2026 ~09:40 WIB): BTC ~$44,600 after a -16% day,
intraday low ~$42,000, Fear & Greed at 8 (extreme fear). The call bets on
a relief bounce toward $48,000 by Monday, grounded in the leverage flush
and capitulation reading — not a fantasy moon target.
"""

import os

ENTRY = (
    "BTC bounces to $48,000 by Monday: the $42,000 flush liquidated "
    "leveraged longs, Fear & Greed at 8 marks capitulation, dip buyers "
    "defend $40,000."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
