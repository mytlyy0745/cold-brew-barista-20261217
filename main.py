"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one short, repeatable cold brew concentrate recipe to
/output/entry.txt (falling back to ./entry.txt locally).
Standard library only.
"""

import os

ENTRY = (
    "1)100g coarse (breadcrumb) medium-roast coffee+800g filtered cold "
    "water (1:8); wet all. 2)Cover, steep 16h room temp. 3)Filter, "
    "never press=bitterness. Dilute 1:1 ice; fridge 7d."
)


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, cap is 180"
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(ENTRY)
    print(f"({len(text)} chars incl. newline, written to {out})")


if __name__ == "__main__":
    main()
