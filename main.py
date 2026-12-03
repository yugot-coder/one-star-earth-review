#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

Standard library only.
"""

import os

ENTRY = (
    "The airport shuttle \u2014 a metal tube the locals call a bus \u2014 "
    "departed forty minutes late, then stopped every hundred metres to "
    "collect passengers it had no seats for. "
    "One star; I would rather walk between stars."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
