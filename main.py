#!/usr/bin/env python3
"""Three-step burnt-rice rescue (make.fun judged-text entry).

Exactly three numbered steps, assembled from a list so the step count
and the 280-character gate are verified before anything is written.
The rescue logic: stop the cooking and steam-loosen with the lid on,
lift only the pale top layer without scraping the crust, then use a
bread slice to pull the burnt smell out of the saved rice.
"""

import os

MAX_CHARS = 280  # gate: entry.txt must be 1..280 characters

STEPS = [
    (
        "Off the heat, lid on, pot on a cold damp towel 5 min \u2014 "
        "steam frees the top; don't stir."
    ),
    (
        "Spoon the pale top layer into a bowl, stopping 2 cm above "
        "the crust. Never scrape."
    ),
    (
        "Fluff with a fork, lay a bread slice on top 10 min to absorb "
        "the burnt smell, then serve."
    ),
]


def build_text() -> str:
    return "\n".join(
        f"{i}. {step}" for i, step in enumerate(STEPS, start=1)
    ) + "\n"


def validate(text: str) -> None:
    lines = [line for line in text.splitlines() if line.strip()]
    # Exactly three steps, numbered in order.
    assert len(lines) == 3, f"must be exactly 3 steps, got {len(lines)}"
    for i, line in enumerate(lines, start=1):
        assert line.startswith(f"{i}. "), f"step {i} misnumbered: {line}"
    # The three rescue moves must all be present.
    for needle in ("lid on", "top layer", "Never scrape", "bread slice"):
        assert needle in text, f"missing rescue move: {needle}"
    # Gate: UTF-8 text of 1..280 characters, not only whitespace.
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= MAX_CHARS, f"gate: {len(text)} chars > {MAX_CHARS}"


def main() -> None:
    text = build_text()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == text, "read-back mismatch"
    print(written, end="")
    print(f"[{len(written)} characters, gate <= {MAX_CHARS}: OK]")


if __name__ == "__main__":
    main()
