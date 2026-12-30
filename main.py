"""Write the bus's one-sentence excuse to /output/entry.txt."""

from pathlib import Path

ENTRY = "I didn't miss your stop — I just knew you weren't emotionally ready to arrive yet."


def main() -> None:
    # Gate: UTF-8 text of 1-280 characters, exactly one sentence.
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
