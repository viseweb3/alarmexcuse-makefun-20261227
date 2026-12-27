"""Alarm-clock excuse-note entry.

Written in the clock's own voice as a note to the boss: it did ring,
the owner negotiated, and the snooze button gets the blame for the
treaty that let him sleep in.
"""

import os
from pathlib import Path

# Finisher check 27 Dec: entry unchanged, gate re-verified before submit.
# 132 characters, inside the 200-character gate from RULES.txt.
ENTRY = (
    "Dear boss: I rang at six, he negotiated like a hostage, and my "
    "snooze button—an enabler I never asked for—signed the treaty at 6:27."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
