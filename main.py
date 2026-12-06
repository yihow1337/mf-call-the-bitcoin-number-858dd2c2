#!/usr/bin/env python3
"""Write this entry's Bitcoin price call to the competition output directory.

The call is a constant below, identical to entry.txt, so every run emits the
same 272 bytes with no clock, no randomness and no network.
"""

import os
import pathlib

CALL = (
    "$94,250 at 00:00 UTC on 8 December 2026: with the FOMC decision 43 "
    "hours out, dealers long gamma at the $95,000 strike compress the "
    "range, and ETF creations shut since 16:00 ET leave the day's 450 BTC "
    "of issuance without a primary bid, so spot settles 0.8% under the pin.\n"
)


def main():
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
