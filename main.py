"""Explain your job to Grandma: cloud engineer, faraway cupboard."""

from pathlib import Path

ENTRY = (
    "Grandma, I'm a cloud engineer: I keep other people's photo albums "
    "in a faraway cupboard and fix the lock whenever the rain gets in."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200
MAX_WORDS = 25


def validate(entry: str) -> None:
    assert entry.strip() and 1 <= len(entry) <= MAX_CHARS
    assert len(entry.split()) <= MAX_WORDS
    assert "\n" not in entry


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
