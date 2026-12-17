#!/usr/bin/env python3
"""Entry for Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one line to /output/entry.txt: the subject line of a software bug
report in which the reporter is obviously the one at fault.
"""
import os

LINE = (
    "Urgent: the two-factor codes go to the phone, which is at the bottom of "
    "a lake since June, please advise ASAP"
)


out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
