#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — entry 1.

Writes one line (142 characters, within the 1-159 cap) to /output/entry.txt:
the funniest excuse for being late to work.

The line: caught in the revolving door with the CEO, doing three full laps
rather than admit not knowing which floor was mine. A straight-faced,
self-inflicted embarrassment — the excuse is true in spirit, the laugh
lands on the first read, and the premise (revolving door + the boss
watching) is one the rest of the field is not using: no alarm, no traffic,
no dog, no smart lock, no lift, no goose.
"""
import os

LINE = (
    "Sorry I'm late \u2014 I got caught in the revolving door with the CEO "
    "and did three full laps rather than admit I didn't know which floor "
    "was mine."
)


def validate(text: str) -> str:
    """Gate mirror: the sealed scorer needs UTF-8 text of 1-159 chars,
    a single line, not only whitespace. Fail loudly here, not on the server."""
    text = text.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 159, f"entry must be 1-159 chars, got {len(text)}"
    # Criterion 1 of the judge brief: the line must read as an excuse for
    # being late to work, not a general joke. Guard the wording here so a
    # future edit cannot silently drop the excuse framing.
    assert "late" in text.lower(), "entry must read as an excuse for being late"
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
