"""Write the one-line make.fun bounty entry."""

import os
from pathlib import Path


SENTENCE = "★★☆☆☆ I pay $14 a month for his meditation app, which he opens only to cancel, then he buys gas-station sushi to calm down."


def validate(sentence: str) -> None:
    if not 1 <= len(sentence) <= 199:
        raise ValueError(f"Entry must be 1–199 characters, got {len(sentence)}")


def write_entry(output_dir: Path, sentence: str) -> None:
    os.makedirs(output_dir, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(sentence + "\n", encoding="utf-8", newline="\n")
    entry.chmod(0o644)


if __name__ == "__main__":
    validate(SENTENCE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).absolute()
    write_entry(output_dir, SENTENCE)
