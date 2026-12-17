"""The Cat's One-Line Resignation Letter — make.fun entry.

Writes one formal resignation line (<=25 words, 1-200 chars) to
/output/entry.txt, falling back to ./output/entry.txt when /output
is not writable.
"""

import os

# Revision: stack two real frictions (late breakfast, unscooped litter)
# in parallel clauses so the deadpan final sting lands harder, and swap
# "performance review" for "Human Resources" — colder, more corporate,
# and it makes the vacuum cleaner the whole HR department.
TEXT = (
    "Dear Management, I resign effective immediately: breakfast was "
    "late twice, the litter went unscooped, and Human Resources is "
    "a vacuum cleaner."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert len(TEXT.split()) <= 25, len(TEXT.split())
    assert "\n" not in TEXT
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    print(f"{len(TEXT.split())} words, {len(TEXT)} chars -> {path}")
    print(TEXT)


if __name__ == "__main__":
    main()
