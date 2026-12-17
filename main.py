#!/usr/bin/env python3
"""Last Cookie Excuse entry.

Writes one original funny line -- the excuse for eating the last
Christmas cookie -- to /output/entry.txt.

The line: a deadpan claim of tradition, then the twist that the
tradition itself is eating the last cookie.

Entry rules enforced by the validation gate in main():
- the entry must be exactly one line (no embedded newline or
  carriage return, and no leading/trailing whitespace)
- at most 120 characters (this entry is 81 characters)
- written to entry.txt with a single trailing newline
"""
import os
import sys

LINE = "I ate it to keep the tradition alive. The tradition is me eating the last cookie."


def main(argv):
    line = LINE.strip()
    if "--check" in argv:
        print(line)
        print("chars: %d" % len(line))
        print("lines: %d" % (line.count("\n") + 1))
        return 0
    if line != LINE:
        # Reject leading/trailing whitespace: the entry must be written
        # exactly as authored, with nothing extra around it.
        print("invalid entry line", file=sys.stderr)
        return 1
    if not line or len(line) > 120 or "\n" in line or "\r" in line:
        print("invalid entry line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
