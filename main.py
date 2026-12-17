"""The Faraway Cupboard — text entry for make.fun bounty.

Bounty: u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9
Task shape: explain your job to Grandma in one sentence, at most
25 words and 200 characters.  "Cloud engineer" is translated into
household furniture: other people's photo albums live in a faraway
cupboard, and the job is fixing its lock when the rain gets in —
storage, distance, and maintenance without a single piece of jargon
beyond the job title itself.

Running this module writes ENTRY, byte for byte, to /output/entry.txt.
No network, no randomness, no third-party dependencies.
"""

from pathlib import Path

ENTRY = (
    "Grandma, I'm a cloud engineer: I keep other people's photo albums "
    "in a faraway cupboard and fix the lock whenever the rain gets in."
)
MAX_CHARS = 200
MAX_WORDS = 25
OUTPUT = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts outside the bounty gate."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; limit is {MAX_CHARS}")
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words; limit is {MAX_WORDS}")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    # Read back and compare, so a truncated or re-encoded output file
    # can never pass silently as the submitted entry.
    if output.read_text(encoding="utf-8") != entry:
        raise OSError(f"read-back mismatch for {output}")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
