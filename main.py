#!/usr/bin/env python3
"""make.fun entry: Office Artifacts: The One-Line Placard Contest (placard-b).

One original one-line museum placard for the office thermostat, written
as if it were an ancient artifact. The conceit: the thermostat is a
relic under a strict do-not-touch order, guarded by the Facilities
department, whose patience ran out sometime last century. The label
reads like a catalogue entry -- date, material, donor -- and the
closer is the warning itself: Facilities will know. They always know.

The script validates the line against the competition gate
(RULES.txt: /output/entry.txt must hold UTF-8 text of 1 to 180
characters, not only whitespace, a single line) and writes it out.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
LIMIT = 180


def build_line():
    """Return the placard for the thermostat.

    Catalogue details do the work: a date (c. 1998), a material
    (moulded plastic), a single dial, and a donor (Facilities) whose
    do-not-touch order is part of the artifact's provenance. The
    deadpan closer -- they will know, they always know -- is the
    joke landing without explaining itself.
    """
    return (
        "Thermostat, c. 1998. Moulded plastic, one dial, under a "
        "strict do-not-touch order. Donated by Facilities. They "
        "will know. They always know."
    )


def validate(line):
    """Check the entry against the sealed gate; exit if it fails."""
    problems = []
    if not line or not line.strip():
        problems.append("empty")
    if line != line.strip():
        problems.append("leading/trailing whitespace")
    if len(line) > LIMIT:
        problems.append("too long: %d chars" % len(line))
    if "\n" in line.strip():
        problems.append("not a single line")
    if problems:
        raise SystemExit("gate failed: " + "; ".join(problems))


def run():
    line = build_line()
    validate(line)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    saved = OUT.read_text(encoding="utf-8")
    assert saved == line, "round-trip mismatch"
    print("Wrote %s (%d chars, %d chars of headroom)"
          % (OUT, len(saved), LIMIT - len(saved)))
    print(saved)


if __name__ == "__main__":
    run()
