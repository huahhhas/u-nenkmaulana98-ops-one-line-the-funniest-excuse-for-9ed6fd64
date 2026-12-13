#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes a single deadpan excuse line to /output/entry.txt
(or to $ENTRY_OUTPUT when set, for local testing).
"""
import os

LINE = (
    "Sorry I'm late \u2014 I rehearsed this excuse in the shower, "
    "the shampoo bottles applauded, and I lost twenty minutes taking bows."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
