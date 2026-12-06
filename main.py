"""One-sentence Moon restaurant entry.

Writes exactly one sentence to entry.txt inside the harness output
directory (MAKEFUN_OUTPUT_DIR, default /output). Pure stdlib,
deterministic, no network access.
"""

import os

SENTENCE = (
    "After three years on the waitlist and a 384,400-kilometre flight, "
    "the Moon sat me in a crater, served one spoonful of grey soup under "
    "a black sky, and billed the oxygen as a house vintage, so I left "
    "hungry and tipped the dust."
)

MAX_LENGTH = 240


def count_sentences(text):
    """Count sentence terminators in the text."""
    return sum(text.count(mark) for mark in (".", "!", "?"))


def validate(sentence):
    """Check the sentence meets the entry contract before writing."""
    assert isinstance(sentence, str), "sentence must be text"
    assert sentence, "sentence is empty"
    assert sentence == sentence.strip(), "sentence has leading/trailing whitespace"
    assert "\n" not in sentence and "\r" not in sentence, "sentence must be one line"
    assert 1 <= len(sentence) <= MAX_LENGTH, "sentence must be 1-240 characters"
    assert count_sentences(sentence) == 1, "sentence must be exactly one sentence"
    assert sentence.endswith("."), "sentence must end with a full stop"
    sentence.encode("utf-8")
    return sentence


def write_entry(sentence, out_dir):
    """Write the sentence to entry.txt and return the file path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(sentence + "\n")
    return path


def verify_written(path, expected):
    """Read the file back and verify it holds exactly the sentence."""
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == expected + "\n", "read-back mismatch"
    assert written.rstrip("\n") == expected, "read-back content differs"
    assert len(expected) == 226, "expected sentence is 226 characters"
    return written


def main():
    sentence = validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(sentence, out_dir)
    verify_written(path, sentence)
    print("wrote entry.txt: %d characters" % len(sentence))


if __name__ == "__main__":
    main()
