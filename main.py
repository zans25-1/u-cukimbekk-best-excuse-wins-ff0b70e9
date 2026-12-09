#!/usr/bin/env python3
"""Best Excuse Wins — a program that writes one killer excuse.

The program writes exactly one line to /output/entry.txt: a single
sentence, specific and sayable out loud, offering the funniest excuse
for missing a deadline. The output is fully deterministic: the same
bytes on every run.
"""

import os

LINE = "I outsourced the deadline to my future self, and he just handed in his notice."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
