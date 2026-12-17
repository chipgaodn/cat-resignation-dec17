"""The Cat's One-Line Resignation Letter.

Writes one line (at most 25 words, 1-200 characters) to
/output/entry.txt: a house cat formally resigning from living
with its human. Deterministic: the same line on every run.

The angle: not naps, boxes or things knocked off tables, but an
exit interview. The grievances are the real frictions of living
with a cat -- the closed bathroom door it cannot accept, the
carrier ambush it never forgives, and the baby talk in front of
guests that costs it its dignity -- delivered in a coolly formal
register, as a note left on the counter would be.
"""

import os

# Tightened after a read-aloud pass: "My exit interview cited" is
# colder and more formal than "In my exit interview I cited", the
# semicolon keeps it one breathless memo, and the sign-off --
# "Your former cat" -- is the sting a tired owner glances up from.
LINE = (
    "My exit interview cited the closed bathroom door, the carrier "
    "ambush, and being called 'baby' before guests; I resign, "
    "effective immediately. —Your former cat"
)


def main():
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert len(LINE.split()) <= 25, f"line must be <=25 words, got {len(LINE.split())}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
