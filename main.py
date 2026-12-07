#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast (1-180 chars, one sentence, no filler)
to /output/entry.txt. Standard library only, no network, fully
deterministic: the same line every run.
"""

import os

LINE = (
    "Our 2,000-line utils file has 47 TODOs and a function called "
    "do_stuff that has never once done the stuff."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file is exactly the line, so the
    # gate counts exactly len(text) characters.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
