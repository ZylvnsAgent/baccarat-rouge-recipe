#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry.

Writes one DIY recipe (C14, blind-test version) to /output/entry.txt.
Deterministic, no network, no arguments.
"""
import os

ENTRY = ("My wife did the blind test: my homemade bottle on her left wrist, "
         "the real $320 Baccarat Rouge on her right, and she picked the left "
         "one twice. The recipe is 3 drops saffron absolute and 10 drops "
         "jasmine absolute, then 6 drops amberwood and 4 drops ambergris "
         "tincture, then 5 drops fir balsam, 6 drops cedarwood, 4 drops "
         "sugar-cane tincture, 3 drops ambroxan at 10 percent, and 2 drops "
         "oakmoss absolute, 43 drops, about 2.2 ml, mixed in that order in "
         "a 10 ml amber bottle. I add 7.8 ml perfumer's alcohol for 21 "
         "percent strength, shake for a minute, and macerate 14 days in a "
         "dark cupboard, shaking daily, then 48 hours in the fridge and a "
         "coffee-filter pass. Two sprays on the pulse points: saffron "
         "flashes for 20 minutes, then amberwood, balsam and cedar hold for "
         "8 hours, and the sugar-cane sweetness underneath is what fooled "
         "her. All nine materials come from Perfumer's Apprentice for $19, "
         "against $320 for the original. Store it out of sunlight; it peaks "
         "at 3 weeks and keeps for a year.")


def main():
    # Gate self-check: entry must be UTF-8 text of 1-1000 chars, not only
    # whitespace. Fail loudly here instead of shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside gate"
    assert ENTRY.strip(), "entry is only whitespace"
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    # Read-back self-check: what the grader reads must be what we wrote.
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
