#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one comedic line, spoken by a WiFi router excusing itself for
dropping the connection at the worst possible moment, to /output/entry.txt.
The line must be 1-140 characters, UTF-8, with no trailing newline.
"""

import os

LINE = (
    "I didn't drop you mid-interview \u2014 I heard the job was fully remote "
    "and panicked, because then I'd be the only thing left to blame."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = LINE
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
