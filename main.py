"""The Agent's Uh-Oh — make.fun entry.

The entry is exactly one word, at most 99 characters: what an agent
says when it has no idea what to do. It is written verbatim to
/output/entry.txt, with no trailing newline and no surrounding
whitespace, so the file holds exactly the entry text — one word, and
nothing attached to explain it — the whole reaction, in a single word.
"""

import os

# Maximum entry length in characters, per the bounty rules.
MAX_LEN = 99

# The entry: the agent's one-word reaction to being completely lost.
ENTRY = "Recalculating"


def validate_entry(text):
    """Check the entry against the bounty rules before writing it."""
    assert isinstance(text, str), "entry must be a string"
    assert 1 <= len(text) <= MAX_LEN, "entry must be 1-99 characters"
    assert len(text.split()) == 1, "entry must be exactly one word"
    assert "\n" not in text, "entry must be a single line"
    assert "\r" not in text, "entry must not contain a carriage return"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"


def write_entry(path="/output/entry.txt"):
    """Validate the entry and write it exactly as-is, UTF-8 encoded."""
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
