#!/usr/bin/env python3
"""Name a Tiny Holiday for Today.

Writes one tiny invented holiday -- a name plus a one-line way to
celebrate it -- to /output/entry.txt, capped at 140 characters.

Deterministic: the holiday is a constant, there is no randomness, no
clock, no network and no input. Two runs produce byte-identical
output. Stdlib only. The output directory is /output (overridable
with MAKEFUN_OUTPUT_DIR for local testing only).
"""

import os
from pathlib import Path

HOLIDAY = (
    "Leftovers' Birthday: stick a candle in yesterday's leftovers, "
    "sing one soft verse, and eat the first bite like it's cake."
)


def main() -> None:
    # Enforce the gate ourselves: 1 to 140 characters, not only
    # whitespace. The holiday above is 121 characters.
    if not 1 <= len(HOLIDAY) <= 140 or not HOLIDAY.strip():
        raise SystemExit("holiday must be 1-140 characters of text")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # The grader reads outputs as another user: files 0644.
    target = out_dir / "entry.txt"
    target.write_text(HOLIDAY, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
