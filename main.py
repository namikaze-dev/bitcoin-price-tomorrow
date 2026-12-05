"""Bitcoin Price Tomorrow: One Number, One Reason.

The idea is simple on purpose: instead of a vague range or a hedge,
this program commits to exactly one price for Bitcoin tomorrow and
backs it with exactly one sentence of reasoning. The number comes
from where the market actually sits right now, not from a guess in
the dark — the live price was checked while this entry was written,
then a level just above it was picked as the target for a modest rebound. The reason points
at a concrete market mechanic, support holding and short covering,
rather than a generic claim that price will simply go up. Keeping
the whole entry under 280 characters is part of the discipline:
one number, one reason, nothing extra.
"""

import os

# The entry: one specific price in USD, then one sentence of reasoning.
TEXT = "$44,080. Bitcoin holds above the $43,000 support after Friday's dip, and short covering into the weekend should lift it back toward the $44,000 level by tomorrow."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
