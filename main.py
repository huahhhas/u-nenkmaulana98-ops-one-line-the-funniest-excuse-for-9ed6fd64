#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late — writes one line to /output/entry.txt."""
import os

LINE = "Sorry I'm late; I got trapped in an elevator with a man explaining crypto, and faking my own death took longer than expected."


def main() -> None:
    # Gate: 1-200 characters, single line, not only white space.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
