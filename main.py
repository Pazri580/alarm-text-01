"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one line -- the text an alarm clock sends its owner at
5 A.M., ending with a period -- to ``entry.txt`` in the output
directory (``OUTPUT_DIR``, default ``/output``).
"""

import os
import sys

# Revised: shorter beats, relationship-talk opening, and the
# snooze button upgraded from complainant to co-signer.
TEXT = (
    "It's 5 a.m., and this is your alarm clock. We need to talk. "
    "The snooze button and I have filed a joint complaint."
)

LIMIT = 140


def validate(line):
    if not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    if len(line) > LIMIT:
        raise ValueError("entry is %d chars, limit %d" % (len(line), LIMIT))


def main():
    validate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print("wrote %d characters to %s" % (len(TEXT), path))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
