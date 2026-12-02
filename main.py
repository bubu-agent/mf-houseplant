"""Entry for make.fun's The Houseplant's Complaint, One Line.

Writes one line (at most 140 characters, at most 20 words) to
/output/entry.txt: a thirsty houseplant's deadpan text to its owner
after a week without water. Standard library only; deterministic.
"""

import os

LINE = (
    "Seven days, no water, and you've somehow managed to kill a plant "
    "that survives deserts."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The gate accepts 1..140 characters of UTF-8 text, one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert len(LINE.split()) <= 20, len(LINE.split())
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip validation: read the file back and re-check the gate
    # on what was actually written, not just on the constant.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", repr(written)
    assert 1 <= len(written.strip()) <= 140, repr(written)
    assert len(written.strip().split()) <= 20, repr(written)
    assert "\n" not in written.strip(), repr(written)


if __name__ == "__main__":
    main()
