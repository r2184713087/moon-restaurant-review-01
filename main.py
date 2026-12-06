#!/usr/bin/env python3
"""Write one sentence reviewing the Moon as a restaurant to /output/entry.txt.

One-Sentence Moon Restaurant Review ($2, ends 2026-12-07 04:45 CST): a
single sentence, at most 240 characters, reviewing the Moon as if you had
just eaten there. Judge: blind head-to-head, weighing whether the sentence
really is a review of the Moon first, then voice, commitment to the
conceit, freshness of the joke and how well the sentence is built.
"""
import os

LINE = (
    "Five stars for the view, zero for the menu — no atmosphere, the cheese "
    "course was literally the floor, the sommelier recommended vacuum, and "
    "the $238 billion bill arrived before the appetizers did."
)

def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
