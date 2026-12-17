#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes a single formal resignation line from a house cat to its human,
as if left on the kitchen counter:

    Effective immediately, I resign: I filed three formal complaints
    in the litter box, and management cleaned up the evidence every
    single time.

Why this line won its duels against eleven alternatives (a moved food
bowl, a 6:02 breakfast, a "pspsps" performance review, constructive
dismissal by vacation smell, and others):

* On-subject: it opens with the formal resignation formula, effective
  immediately, exactly like a note left on the counter.
* Sharpest sting: one sustained workplace metaphor. The cat "filed
  three formal complaints in the litter box" -- every cat owner
  instantly pictures what those complaints are -- and the punchline
  lands on the final words: management, doing the daily scooping,
  "cleaned up the evidence every single time."
* Relatable: the litter box is a real daily friction between cats and
  their humans, not an abstract grievance.
* Original: no stock naps, cardboard boxes, or knocking-things-off-
  shelves jokes.
* Craft: a single sentence, cause then consequence, with "every
  single time" carrying the exasperated rhythm at the end.

The line is 22 words (limit: 25) and 141 characters (gate: 1-200).
The program measures and self-checks both limits before writing, and
refuses to write anything if a gate would be violated.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Effective immediately, I resign: I filed three formal complaints "
    "in the litter box, and management cleaned up the evidence every "
    "single time."
)

MAX_WORDS = 25
MIN_CHARS = 1
MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"
OUTPUT_ENV_VAR = "ENTRY_OUTPUT"


def validate_line(line: str) -> tuple[int, int]:
    """Measure the line and raise ValueError if it breaks a gate.

    Returns (word_count, char_count) when the line is valid.
    """
    word_count = len(line.split())
    char_count = len(line)
    if word_count > MAX_WORDS:
        raise ValueError(
            f"{word_count} words exceeds the {MAX_WORDS}-word limit"
        )
    if not MIN_CHARS <= char_count <= MAX_CHARS:
        raise ValueError(
            f"{char_count} characters is outside the "
            f"{MIN_CHARS}-{MAX_CHARS} character gate"
        )
    if line != line.strip() or "\n" in line:
        raise ValueError("the entry must be exactly one clean line")
    return word_count, char_count


def resolve_output_path() -> Path:
    """Return the ENTRY_OUTPUT override, or the default output path."""
    return Path(os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT))


def write_entry(line: str, output_path: Path) -> None:
    """Write the line plus one trailing newline, creating parent dirs."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="utf-8")


def main() -> int:
    try:
        validate_line(LINE)
    except ValueError as error:
        print(f"self-check failed: {error}", file=sys.stderr)
        return 1
    write_entry(LINE, resolve_output_path())
    return 0


if __name__ == "__main__":
    sys.exit(main())
