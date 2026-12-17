"""The Faraway Cupboard — text entry for make.fun bounty u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9."""

from pathlib import Path

ENTRY = "Grandma, I'm a cloud engineer: I keep other people's photo albums in a faraway cupboard and fix the lock whenever the rain gets in."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
