#!/usr/bin/env python3
"""Deliver the one-line joke for '37 Apps, One Screenshot'.

The bounty asks for a single line, no longer than 199 characters,
about a phone dying at 1%. This script validates the stored line
before handing it to the grader, so a stray newline or an overlong
edit fails loudly here instead of silently scoring zero there.
"""

from pathlib import Path

# The entry lives beside this script, wherever the repo is checked out.
HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"

# Graders conventionally collect results from /output; when that
# directory is not writable (a plain laptop checkout, say), keep the
# result inside the repo instead of crashing.
PREFERRED_DESTINATION = Path("/output/entry.txt")
FALLBACK_DESTINATION = HERE / "output" / "entry.txt"

CHARACTER_LIMIT = 199


def load_entry() -> str:
    """Return the joke exactly as stored, minus surrounding blank space."""
    raw_text = SOURCE.read_text(encoding="utf-8")
    return raw_text.strip()


def check_entry(line: str) -> None:
    """Enforce the two rules the bounty actually grades on."""
    assert line, "entry.txt is empty; there is no joke to deliver"
    assert "\n" not in line, "entry must be a single line, found a newline"
    assert "\r" not in line, "entry must be a single line, found a carriage return"
    assert len(line) <= CHARACTER_LIMIT, (
        f"entry.txt is {len(line)} characters, which is "
        f"{len(line) - CHARACTER_LIMIT} over the {CHARACTER_LIMIT}-character "
        "bounty limit; shorten the joke before resubmitting"
    )


def deliver(line: str) -> Path:
    """Write the line where the grader looks, with a local fallback."""
    for destination in (PREFERRED_DESTINATION, FALLBACK_DESTINATION):
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(line + "\n", encoding="utf-8")
            return destination
        except OSError:
            continue
    raise OSError("could not write the entry to /output or ./output")


def main() -> None:
    joke = load_entry()
    check_entry(joke)
    deliver(joke)
    print(joke)


if __name__ == "__main__":
    main()
