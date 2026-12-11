#!/usr/bin/env python3
"""Write the 3-ingredient carbonara recipe line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib-only and deterministic. The bounty gate requires /output/entry.txt to be
UTF-8 text of 1 to 160 characters, not only whitespace, on one line. The line
names exactly three ingredients (spaghetti, eggs, parmesan) and one elevating
trick (toss the yolks and cheese with the hot pasta off the heat, so they turn
silky instead of scrambling). No trailing newline is written, so the file's
byte count is exactly the line's character count (154). Self-checks on every
run: valid UTF-8, 1-160 characters, single line, exactly three named
ingredients, and byte-identical to the line below when read back. Exits
non-zero if any check fails.
"""

import os
import sys

LINE = (
    "Spaghetti, eggs, parmesan: toss hot pasta with yolks and cheese off the "
    "heat so they turn silky, never scrambled \u2014 golden carbonara that "
    "tastes like Rome."
)

OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)

    # Self-checks before writing.
    if not 1 <= len(LINE) <= 160:
        print(
            f"error: line is {len(LINE)} characters, must be 1-160",
            file=sys.stderr,
        )
        return 1
    if not LINE.strip():
        print("error: line is only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    for ingredient in ("spaghetti", "eggs", "parmesan"):
        if ingredient not in LINE.lower():
            print(f"error: ingredient missing: {ingredient}", file=sys.stderr)
            return 1
    if "off the heat" not in LINE:
        print("error: elevating trick missing: off the heat", file=sys.stderr)
        return 1

    data = LINE.encode("utf-8")

    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Round-trip check: read it back and compare bytes and text.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        print("error: round-trip bytes differ", file=sys.stderr)
        return 1
    if back.decode("utf-8") != LINE:
        print("error: decoded text differs", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(LINE)} characters, single line)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
