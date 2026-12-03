#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single funny excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: local out/entry.txt).
Deterministic, stdlib only, no network, no arguments.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my cat sat on my laptop, accepted three "
    "meetings, and now I have to attend all of them."
)


def main() -> int:
    # Self-check: the gate is 1-120 chars, one line, not only whitespace.
    assert 1 <= len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE and EXCUSE.strip(), "excuse must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(EXCUSE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
