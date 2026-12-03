"""Microwave's Best Excuse v2 — make.fun entry.

Writes one excuse line to the grader's output file: the line the microwave
gives when it has stopped heating the food but keeps spinning. The line is
written exactly once, as UTF-8 with a trailing newline, and the file is
read back to confirm it matches before the program exits.

Where the line goes (first match wins):
  1. $ENTRY_OUTPUT
  2. $OUTPUT_DIR/entry.txt
  3. $MAKEFUN_OUTPUT_DIR/entry.txt
  4. /output/entry.txt
  5. entry.txt beside this script

Standard library only. Plain open/write, output mode 0644.
"""

import os

EXCUSE = "I spun the plate warm and called it done \u2014 your food was just standing in the wrong place."


def pick_output():
    """Return the output path, honouring the harness's overrides."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        folder = os.environ.get(name)
        if folder:
            return os.path.join(folder, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    if not EXCUSE or "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("the excuse must be one non-empty line")
    if EXCUSE != EXCUSE.strip():
        raise ValueError("the excuse must not start or end with whitespace")
    if len(EXCUSE) > 280:
        raise ValueError("the excuse is longer than 280 characters")
    target = pick_output()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as out:
        out.write(EXCUSE + "\n")
    os.chmod(target, 0o644)
    with open(target, "r", encoding="utf-8", newline="") as check:
        if check.read() != EXCUSE + "\n":
            raise ValueError("the written line does not match the excuse")


if __name__ == "__main__":
    main()
