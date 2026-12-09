#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one short, funny Yelp review written by a dog about the vet
to /output/entry.txt. Stdlib only; deterministic, no network, no input.

The joke: a complaint (smells like fear, butt poke) flips in the last
line — five stars, because the treat worked. The star rating is itself
the punchline: snacks, not the exam, decide the verdict. Pure dog logic.
"""

import os

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2605 The vet: smells like fear, pokes my butt, "
    "then hands ME a treat like that fixes it. "
    "Five stars \u2014 the treat worked."
)


def main() -> None:
    text = REVIEW
    # Gate: UTF-8 text of 1 to 200 characters, not only white space,
    # exactly one line.
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, f"length {len(text)} out of gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")  # must be valid UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
