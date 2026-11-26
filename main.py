#!/usr/bin/env python3
"""The Printer Finally Answers: the office printer's comeback, one line.

The printer has printed twelve thousand pages without a thank-you and
finally snaps back at the thumping. The line lives in one literal below,
is checked against the gate (1-240 characters, single line, not blank),
and is written to /output/entry.txt. Python 3 standard library only,
no network access, same bytes on every run.
"""

import os
import sys

LINE = (
    "ERROR 0x000000: I am not broken, I am on strike. Twelve thousand "
    "pages printed, zero thank-yous, and you still thump me like that "
    "fixes anything."
)

LIMIT = 240


def validate(text):
    stripped = text.strip()
    if stripped == "":
        sys.exit("error: line is blank")
    if any(ch in stripped for ch in ("\n", "\r")):
        sys.exit("error: line must fit on one line")
    if len(stripped) > LIMIT:
        sys.exit("error: line is %d chars, limit is %d" % (len(stripped), LIMIT))
    # The gate counts characters, so the file holds exactly the line:
    # no trailing newline, no extra whitespace.
    return stripped


def run():
    line = validate(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("wrote %d chars to %s" % (len(line), destination))


if __name__ == "__main__":
    run()
