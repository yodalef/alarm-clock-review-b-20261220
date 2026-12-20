"""Entry for the funniest one-line alarm clock review contest.

The review itself is the whole payload: a one-star verdict on the
bedside clock whose snooze button my thumb has been negotiating
with for years, and which still settles every dispute by volume.
"""

import os
import pathlib

# The gate allows at most this many characters in the written text.
CHARACTER_CAP = 140

# My review of the clock on my nightstand, kept to a single line.
# The joke turns on the contrast: years of thumb-polish on the snooze
# button suggest a long negotiation, but the clock never negotiates.
REVIEW_LINE = (
    "One star: nine years of my thumb have polished its snooze button "
    "to a mirror, yet its 6:30 shriek still wins every argument."
)


def emit_review() -> pathlib.Path:
    """Write the review line to entry.txt under the output directory."""
    if not 1 <= len(REVIEW_LINE) <= CHARACTER_CAP:
        raise ValueError(
            f"review is {len(REVIEW_LINE)} characters; cap is {CHARACTER_CAP}"
        )
    if "\n" in REVIEW_LINE:
        raise ValueError("review must stay on one line")
    destination = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(REVIEW_LINE, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = emit_review()
    print(f"wrote {len(REVIEW_LINE)} characters to {written}")
