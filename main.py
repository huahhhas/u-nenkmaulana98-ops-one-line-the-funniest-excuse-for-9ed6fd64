#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Entry for a one-line excuse contest: the speaker is late because
rehearsing the excuse itself became a full shower performance,
complete with applause from the shampoo bottles and a round of
bows that ate twenty minutes. The joke lands through escalation
and self-awareness -- the excuse confesses that preparing it
caused the delay, so it is funny and incriminating at once.

Writes that single line to /output/entry.txt
(or to $ENTRY_OUTPUT when set, for local testing).
"""
import os

LINE = (
    "Sorry I'm late \u2014 I rehearsed this excuse in the shower, "
    "the shampoo bottles applauded, and I lost twenty minutes taking bows."
)


def main() -> None:
    # Contest gate: exactly one line, 1-200 characters stripped.
    # Fail loudly here rather than shipping an entry the gate rejects.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError(f"entry line violates gate: {len(LINE)} chars")
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
