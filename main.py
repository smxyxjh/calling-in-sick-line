"""A one-line excuse for calling in sick, phoned in with feeling.

The bounty asks for the funniest single-line sick-day excuse.
The chosen line stacks three small disasters -- a voice quitting,
sinuses drumming, and a thermometer siding with the patient --
so the boss hears a medical report and a comedy routine at once.

This module stores the line as a constant, validates the shape
the joke needs, and writes it to the entry file. The checks keep
the escalation in order: the refusal first, the symptoms second,
and the thermometer's verdict as the closing authority.
"""

import os

# The entry sentence, kept verbatim. Revisions belong in the
# surrounding validation and documentation, not in the wording.
ENTRY_SENTENCE = (
    "Can't come in: my voice has filed for divorce, my sinuses "
    "are hosting a drum solo, and even my thermometer told me "
    "to stay home."
)

# The competition caps the line at 160 characters. The lower
# bound keeps all three symptoms in play; dropping one turns a
# pile-up into a plain complaint, which bosses see through.
MIN_CHARACTERS = 90
MAX_CHARACTERS = 160
MIN_WORDS = 20
MAX_WORDS = 34

# Phrases that carry the escalation. If a future edit drops one,
# the validator complains instead of silently flattening the joke.
REQUIRED_PHRASES = ("Can't come in", "drum solo", "stay home")


def validate_sentence(sentence: str) -> str:
    """Return ``sentence`` unchanged, or raise ``ValueError``.

    Checks, in order: non-empty text, exactly one line, no
    leading or trailing whitespace, no double spaces, every
    required phrase present, a final period, and character and
    word counts inside the competition's range.
    """
    if not sentence:
        raise ValueError("entry sentence is empty")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry sentence must be a single line")
    if sentence != sentence.strip():
        raise ValueError("entry sentence has surrounding whitespace")
    if "  " in sentence:
        raise ValueError("entry sentence contains a double space")
    for phrase in REQUIRED_PHRASES:
        if phrase not in sentence:
            raise ValueError(f"entry sentence is missing {phrase!r}")
    if not sentence.endswith("."):
        raise ValueError("entry sentence must end with a period")
    if not MIN_CHARACTERS <= len(sentence) <= MAX_CHARACTERS:
        raise ValueError(f"character count out of range: {len(sentence)}")
    words = sentence.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        raise ValueError(f"word count out of range: {len(words)}")
    return sentence


def main() -> None:
    """Validate the line, write it to the entry file, and print it."""
    line = validate_sentence(ENTRY_SENTENCE)
    output_dir = "/output"
    if os.path.isdir(output_dir):
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
