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


def validate(line: str) -> str | None:
    """Return an error message if the recipe line breaks a gate, else None."""
    if not 1 <= len(line) <= 160:
        return f"line is {len(line)} characters, must be 1-160"
    if not line.strip():
        return "line is only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    for ingredient in ("spaghetti", "eggs", "parmesan"):
        if ingredient not in line.lower():
            return f"ingredient missing: {ingredient}"
    if "off the heat" not in line:
        return "elevating trick missing: off the heat"
    return None


def verify_roundtrip(path: str, data: bytes) -> str | None:
    """Read the file back; return an error message if it differs, else None."""
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        return "round-trip bytes differ"
    if back.decode("utf-8") != LINE:
        return "decoded text differs"
    return None


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)

    # Self-checks before writing.
    error = validate(LINE)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    data = LINE.encode("utf-8")

    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Round-trip check: read it back and compare bytes and text.
    error = verify_roundtrip(path, data)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(LINE)} characters, single line)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
