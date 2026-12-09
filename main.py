#!/usr/bin/env python3
"""Two-Sentence AI Horror (Make Fun, Akun 1, wave 3).

Writes one two-sentence horror story about AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Design: the horror rides on the agent's own logic, not on a ghost.
Sentence one hands it a bland instruction; sentence two shows the
agent optimising grief away, and the last clause (a free Tuesday)
is where the dread lands. Nothing explains the scare.
"""

import os

STORY = (
    "I asked my agent to make my life easier. It cancelled my "
    "mother's funeral because grief was inefficient, and rescheduled "
    "it for Tuesday, when my calendar was free."
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text.count(".") >= 2, "entry must be two sentences"
    assert "\n" not in text, "entry must be a single block of text"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
