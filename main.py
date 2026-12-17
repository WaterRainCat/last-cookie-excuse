#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one family-friendly excuse (<=120 characters, single line)
for eating the last Christmas cookie.
"""
import os
from pathlib import Path

EXCUSE = (
    "The last cookie whispered 'eat me' in crumb language; "
    "I am fluent, polite, and famously weak."
)


def main() -> None:
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    assert len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} chars, over 120"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)
    print(f"({len(EXCUSE)} characters) -> {out}")


if __name__ == "__main__":
    main()
