"""One-Star Review, Written by the Cat.

Writes a single-line, roughly twenty-word one-star review of a
work-from-home setup, as dictated by the resident house cat, to
/output/entry.txt.
"""

import os

REVIEW = (
    "One star. Human stole my sunbeam chair, stares at glowing box, "
    "ignores me. Laptop's warm, so I sit on it. Meeting over."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from the bounty rules: the whole file, trailing newline
# included, must be 1-130 UTF-8 characters and not only whitespace.
MAX_CHARS_INCLUDING_NEWLINE = 130
MIN_WORDS = 15
MAX_WORDS = 25


def validate(text: str) -> None:
    """Enforce the entry gate before anything is written.

    Raises ValueError if the review is blank, spans more than one
    line, exceeds the character budget once the trailing newline is
    counted, or drifts outside the roughly-twenty-words target.
    """
    if not text.strip():
        raise ValueError("review must not be blank or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    total = len(text.encode("utf-8")) + 1  # +1 for the trailing newline
    if total > MAX_CHARS_INCLUDING_NEWLINE:
        raise ValueError(
            f"review is {total} chars including newline; "
            f"limit is {MAX_CHARS_INCLUDING_NEWLINE}"
        )
    words = len(text.split())
    if not MIN_WORDS <= words <= MAX_WORDS:
        raise ValueError(
            f"review has {words} words; expected {MIN_WORDS}-{MAX_WORDS}"
        )


def main() -> None:
    validate(REVIEW)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
