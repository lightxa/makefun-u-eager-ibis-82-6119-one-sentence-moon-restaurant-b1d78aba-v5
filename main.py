"""One-sentence Moon restaurant review (variant 5: the waitlist).

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt. Pure standard library, deterministic, no network.

The angle is new against variants 1-4: the reservation. Three years
on the waitlist, a 384,400-kilometre flight, and the reward is a
crater for a table, one spoonful of grey soup under a black sky, and
the oxygen billed as a house vintage.
"""

import os
import sys

MAX_CHARS = 240

REVIEW = (
    "After three years on the waitlist and a 384,400-kilometre flight, "
    "the Moon sat me in a crater, served one spoonful of grey soup "
    "under a black sky, and billed the oxygen as a house vintage, so "
    "I left hungry and tipped the dust."
)


def validate(text):
    """Check the entry against the gate: 1-240 chars, one sentence."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 240 limit" % len(stripped))
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return stripped


def main():
    text = validate(REVIEW)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
