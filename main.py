"""Observation-first cold-email subject lines, built from one template.

A busy stranger deletes anything that smells like a blast. This entry
bets on the opposite signal: proof the sender actually looked. The
template opens with the recipient's name, names one concrete thing
noticed at their company, then pairs a counted outcome with a short
timeframe and ends on a question the reader can only answer by
opening. Five slots, each one forcing a specific detail instead of
praise, and the filled example is produced by substituting into the
very same template so the two lines can never drift apart.
"""

import os
import sys

# The reusable shape. Bracketed slots are the only parts a sender
# refills; everything else stays fixed so the line always reads the
# same way in a crowded inbox.
TEMPLATE = (
    "[Name], saw [specific observation] at [Company] "
    "\u2014 [number outcome] in [timeframe]?"
)

# One real fill, for a dental practice with quiet Tuesdays. The
# observation carries a count and a weekday, the outcome carries a
# count, and the timeframe is short enough to feel testable.
FILLS = {
    "[Name]": "Lee",
    "[specific observation]": "6 empty chairs Tuesdays",
    "[Company]": "Bright Dental",
    "[number outcome]": "11 bookings",
    "[timeframe]": "14 days",
}

# Words and marks that make a subject line read as spam before it is
# even opened. The entry is checked against them on every run.
SPAM_MARKS = ("free", "guarantee", "act now", "!!!", "$$$", "winner")


def filled_example() -> str:
    """Substitute every slot in TEMPLATE with its FILLS value."""
    line = TEMPLATE
    for slot, value in FILLS.items():
        line = line.replace(slot, value)
    return line


def build_entry() -> str:
    """Assemble the two-line entry: formula first, example second."""
    return "Formula: " + TEMPLATE + "\nExample: " + filled_example()


def check(entry: str) -> None:
    """Fail loudly if the entry breaks the bounty gate or the brief."""
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")
    if len(entry.split()) >= 40:
        raise ValueError("formula plus example must stay under 40 words")
    example = entry.split("\n", 1)[1]
    if "[" in example or "]" in example:
        raise ValueError("example still holds an unfilled slot")
    lowered = entry.lower()
    for mark in SPAM_MARKS:
        if mark in lowered:
            raise ValueError(f"spam mark present: {mark}")


def main() -> int:
    entry = build_entry()
    check(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
