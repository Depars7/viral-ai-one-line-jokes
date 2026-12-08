#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes exactly one original one-line joke to /output/entry.txt.
Deterministic, no network, no input files. The champion line was picked
by a blind mock tournament (Swiss, 0.717) and approved by the owner.
"""

import os

JOKE = "I meal-prepped for the whole week on Sunday, and by Tuesday I was eating cereal over the sink like a raccoon with a mortgage."


def main() -> None:
    # Gate guard: never write an entry that would fail the house gate —
    # one ASCII line, <= 275 chars (5-char margin under the 280 limit).
    assert "\n" not in JOKE and "\r" not in JOKE, "joke must be one line"
    assert all(ord(c) < 128 for c in JOKE), "joke must be ASCII"
    assert 1 <= len(JOKE.encode("utf-8")) <= 275, "joke must fit the gate"
    words = JOKE.split()
    assert len(words) >= 8, "the punchline needs its setup"
    assert JOKE == JOKE.strip(), "no edge whitespace in the entry"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
