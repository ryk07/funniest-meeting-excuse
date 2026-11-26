#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting -- entry program.

Writes one funny one-line excuse for skipping a pointless work meeting
to the output file the harness specifies: $MAKEFUN_OUTPUT_DIR/entry.txt
(in the grading sandbox that directory is /output).

Stdlib only. No network, no files besides the single output.
"""

import os
from pathlib import Path

# The gate allows 1 to 200 characters; keep the cap as a named constant
# so the guard below and the comment above it can never drift apart.
MAX_CHARS = 200

# The excuse: "Sorry, I have to skip — I'm already stuck in a meeting
# about cutting down on meetings, and it's running over."
# (109 characters, 111 bytes — comfortably inside the 200-character gate.)
#
# Why this line, in one beat: the meeting about having fewer meetings
# is itself running over, so the excuse is the problem it complains
# about. It is a concrete office scene everyone recognises, the twist
# lands in the last three words, and it needs no explaining. It is not
# a stock excuse (no bad wifi, no cat, no dentist) — it is the meeting
# eating itself.
LINE = (
    "Sorry, I have to skip \u2014 I'm already stuck in a meeting "
    "about cutting down on meetings, and it's running over."
)


def output_path() -> Path:
    """Resolve the output file without relying on the working directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit("entry line must be 1-200 characters")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    # Round-trip check: what the judge will read must be exactly the line.
    if path.read_text(encoding="utf-8") != text:
        raise SystemExit("output round-trip mismatch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
