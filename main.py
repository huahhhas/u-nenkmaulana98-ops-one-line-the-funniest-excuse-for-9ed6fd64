#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late (round 2 improvement).

A completely different excuse from round 1: a toddler in the lobby
points at the speaker and whispers "that's him", and the speaker
stays to find out what he supposedly did. The joke is the mystery
plus the confession -- no innocent person needs to stay and ask,
so the excuse quietly incriminates him while sounding reasonable.

Writes that single line to /output/entry.txt
(or to $ENTRY_OUTPUT when set, for local testing).
"""
import os

LINE = (
    "Sorry I'm late \u2014 a toddler in the lobby pointed at me and "
    "whispered 'that's him,' so obviously I had to stay and find out "
    "what I'd done."
)


def main() -> None:
    # Contest gate: UTF-8 text of 1-200 characters, one line, not
    # only white space. Fail loudly here rather than shipping an
    # entry the sealed gate scorer would reject unseen.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or not LINE.strip():
        raise ValueError(f"entry line violates gate: {len(LINE)} chars")
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
