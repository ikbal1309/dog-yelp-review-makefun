#!/usr/bin/env python3
"""Write a one-line Yelp review from a dog's point of view to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY = (
    "★★★★☆ The Vet: Smelled like thirty scared dogs, paws slid on the metal table, "
    "stranger stuck a cold beeper up my butt. Docked one star because the wall peanut butter ran out."
)


def write_entry(text: str, output_path: Path = OUTPUT_PATH) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"Entry length must be 1-200 characters, got {len(text)}.")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    write_entry(ENTRY)
