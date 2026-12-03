"""The Easiest Bounty in the World.

Say one word. That is the whole bounty. The word is petrichor: the
smell of rain on dry earth after a long hot spell, a word most people have felt a hundred
times and never owned until now. The program writes it to
/output/entry.txt.
"""

import sys
from pathlib import Path

WORD = "petrichor"

DESTINATION = Path("/output/entry.txt")


def check_text(text):
    """The gate: 1 to 280 characters, not blank, exactly one word."""
    body = text.strip()
    if not body:
        raise ValueError("entry must not be blank")
    if not 1 <= len(body) <= 280:
        raise ValueError("entry is %d chars, gate allows 1-280" % len(body))
    if len(body.split()) != 1:
        raise ValueError("entry must be exactly one word")
    return body


def main(where):
    body = check_text(WORD)
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_text(body + "\n", encoding="utf-8")
    if where.read_text(encoding="utf-8") != body + "\n":
        raise ValueError("round trip mismatch: file does not hold the word")
    print("wrote %s (%d chars)" % (where, len(body)))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION)
