"""Quantum One-Liner Sprint — make.fun entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: a quantum computer's performance review says it was both
promoted and fired at once, and HR cannot decide which outcome counts
until someone observes it — superposition plus measurement collapse,
in the voice of the machine itself. No trailing newline: the gate
counts the file's characters exactly as written.
"""

import os

ENTRY = (
    "My performance review as a quantum computer says 'promoted and fired' "
    "\u2014 HR won't decide which until someone observes me."
)

MAX_CHARS = 280


def validate_entry(text):
    """Check the line against the competition gate: 1-280 chars, one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 280 characters: %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print("wrote %d characters to %s" % (len(entry), path))


if __name__ == "__main__":
    main()
