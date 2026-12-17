# SPDX-License-Identifier: MIT
"""Grandma's Funniest One-Liner — make.fun entry.

One text message in Grandma's voice: sweet, signed, and quietly
ruthless. The will has been changed, the house is yours, but the
wifi password — the real inheritance — goes to your brother, and
somehow visiting hours have improved overnight.

Writes the line to /output/entry.txt using only the Python standard
library, byte for byte the same on every run.
"""
import os

LINE = (
    "I changed my will, sweetie: you get the house, your brother "
    "gets the wifi password. Guess who visits now. xoxo Grandma"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, newline included.
    assert 1 <= len(LINE) <= 119
    assert "\n" not in LINE  # one line, as promised
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
