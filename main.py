#!/usr/bin/env python3
"""Entry for make.fun bounty "The Honest Excuse".

Writes a single-line excuse (max 280 characters) to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output), then reads it back and verifies it.
Standard library only.
"""

import os
import sys

ENTRY = (
    "I finished the draft, but a typo in row four has been quietly moving "
    "every total \u2014 and I've been defending it as a rounding choice. "
    "Give me until 2 to break up with it before it asks for credit."
)

MAX_CHARS = 280
REQUIRED_ARTIFACTS = ("row four", "rounding choice", "asks for credit")


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    # Read back and verify exactly what the grader will see.
    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    assert written == ENTRY + "\n", "entry.txt does not match ENTRY"
    text = written.rstrip("\n")
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    for artifact in REQUIRED_ARTIFACTS:
        assert artifact in text, f"missing key artifact: {artifact}"

    # The joke depends on beat order: cause, confession, break-up, credit.
    beats = ("row four", "rounding choice", "break up with it", "asks for credit")
    positions = [text.index(beat) for beat in beats]
    assert positions == sorted(positions), "entry beats are out of order"
    assert "  " not in text, "entry contains a double space"
    assert text.endswith("."), "entry must end with a full stop"

    print(f"OK: wrote {len(text)}-character entry to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
