#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse (make.fun program/v1 entry).

Writes the entry line to entry.txt in the output directory
(/output by default, or $MAKEFUN_OUTPUT_DIR when set).
"""

import os

LINE = (
    "Sorry, Dana \u2014 I hid in the supply closet at 8:47 rehearsing "
    "how to tell you I quit, and the door only opens from your side."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    payload = LINE + "\n"
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    # Read back and validate our own output against the gate caps
    # (UTF-8 text of 1 to 160 characters) before exiting.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != payload:
        raise SystemExit("entry.txt read-back mismatch")
    text = written.strip()
    if not (1 <= len(text) <= 160):
        raise SystemExit("entry.txt outside the 1-160 character gate")


if __name__ == "__main__":
    main()
