"""The bus explains itself, in exactly one sentence."""

from pathlib import Path

SENTENCE = "I didn't miss your stop — I just knew you weren't emotionally ready to arrive yet."
OUTPUT = Path("/output/entry.txt")


def write_entry() -> None:
    # Competition gate: UTF-8, 1-280 characters, a single sentence.
    assert 1 <= len(SENTENCE) <= 280
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
