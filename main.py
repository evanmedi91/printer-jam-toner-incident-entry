"""The Toner Incident -- the printer explains itself.

Writes exactly one line (152 characters, inside the 1-160
gate) to /output/entry.txt, in the printer's own first-person
voice: it chose page 2, it could smell the deadline's panic,
its cyan has been 'empty' for nine months, and the grudge
underneath it all is that nobody has thanked it since the
toner incident. Revised after a local run: 152 characters,
inside the 160 gate with room to spare.
"""

import os

LINE = (
    "I jammed on page 2 because your deadline smelled like "
    "panic, my cyan is 'empty' for the ninth month, and "
    "nobody has thanked me since the toner incident."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 160
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
