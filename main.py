"""The Funniest Lazy One-Liner — entry program.

The joke: an inbox left undeleted is reframed, word by word, as an
archive — neglect aged into scholarship. The punch lands on the last
word, "scholarly", and the setup re-reads as a lazy person's proud
justification rather than an admission.

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The brief asks for a single line, so
this program also refuses any line break inside the text. Every check
fails loudly: a bad entry raises instead of writing a bad file.
"""

import os
import sys

TEXT = (
    "I don't delete emails — I let them age into historical documents "
    "so ignoring them feels scholarly."
)

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Raise ValueError unless text passes every gate the kit states."""
    if not isinstance(text, str):
        raise ValueError("entry text must be a str")
    # UTF-8 strict: encoding must succeed and round-trip byte for byte.
    raw = text.encode("utf-8", errors="strict")
    if raw.decode("utf-8", errors="strict") != text:
        raise ValueError("entry text does not round-trip as strict UTF-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry text is %d characters; the gate allows %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry text is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    # No control characters: the judge must read exactly the line above,
    # with nothing invisible riding along.
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError("entry text holds a control character")
    return raw


def main():
    raw = validate(TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(raw)
    # Read the file back and prove the bytes on disk are the validated
    # bytes; a short or altered write must fail loudly, not ship.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != raw:
        raise ValueError("written entry does not match the validated text")
    written.decode("utf-8", errors="strict")
    return 0


if __name__ == "__main__":
    sys.exit(main())
