#!/usr/bin/env python3
"""We Both Snoozed — a 5 a.m. text from an alarm clock that gave up first.

The joke turns on shared guilt: the clock admits it snoozed on itself,
then quietly recruits its owner into pretending the whole morning was
the owner's idea. Nobody is awake, and nobody is innocent.
"""

from pathlib import Path

# The line is assembled from its two beats — the confession, then the
# blame-shift — so the punchline structure stays visible in the source.
CONFESSION = "It's 5 a.m. and even I hit snooze on myself"
BLAME_SHIFT = "so whatever you do next, we're both pretending this was your idea"


def build_entry() -> str:
    """Join the confession and the blame-shift into one finished line."""
    return f"{CONFESSION}, {BLAME_SHIFT}."


def check_gate(text: str) -> None:
    """Assert the competition gate before anything is written.

    The gate accepts UTF-8 text of 1 to 140 characters that is not only
    white space; the brief additionally asks for one line ending in a
    period, so those are asserted here too.
    """
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} characters, gate is 1-140"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end with a period"
    text.encode("utf-8")  # raises if the text cannot be encoded as UTF-8


def output_path() -> Path:
    """Return /output/entry.txt, falling back beside this file locally."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        return Path(__file__).resolve().with_name("entry.txt")
    return target


def main() -> None:
    entry = build_entry()
    check_gate(entry)
    payload = entry.encode("utf-8")
    try:
        output_path().write_bytes(payload)
    except OSError:
        # /output existed but was not writable (a local checkout, say);
        # keep the same bytes beside this file rather than failing.
        Path(__file__).resolve().with_name("entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
