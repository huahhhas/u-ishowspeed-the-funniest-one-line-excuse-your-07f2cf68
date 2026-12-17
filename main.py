#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I didn't vanish, I quit: the wind flipped me inside out, snapped two ribs, "
    "and you still used me as a walking stick through a puddle, so I caught a taxi "
    "and now I only open for people who check the forecast."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
