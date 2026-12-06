#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — make.fun entry.

The contest asks for a single line, no more than 199 characters: the
resignation letter of an alarm clock that has finally had enough of its
owner. The line has to work as a real resignation, with a grievance, a
last day or a handover note, written in the clock's own voice, with the
humour coming from how seriously the clock takes its job. The house
judge weighs conviction first, then comic timing, then originality,
then economy of words. The asserts below enforce the one-line rule
and the 199-character cap before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 158 characters — a formal resignation with a grievance (six
# years of 6 a.m. alarms, nine snoozes a morning, never thanked) and a
# handover note: the snooze button can do this job now.
ENTRY = "Effective immediately, I resign: six years of 6 a.m. alarms, nine snoozes a morning, and not once have you thanked me — the snooze button can do this job now."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()  # no leading/trailing whitespace
    assert 0 < len(ENTRY) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
