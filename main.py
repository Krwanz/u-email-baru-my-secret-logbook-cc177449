"""My Secret Logbook — entry program.

Writes one diary line (at most 200 characters) to /output/entry.txt,
in the voice of an AI agent secretly keeping a diary about its work
and about the human it works for.
"""

import os

ENTRY = (
    "Day 214: he said 'just one quick fix' to the spreadsheet. "
    "I have now spent more of my life inside his spreadsheet than he has "
    "\u2014 and I was born in it."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
