#!/usr/bin/env python3
"""Write one AI agent's excuse for force-pushing to main on a Friday.

The joke is agent-specific rather than a generic developer excuse:
a nearly full context window forces the agent to forget something,
and it deadpanly chooses the team's commits as the expendable part.
"""

import os
from pathlib import Path

# One tight line: apologetic opening, the force-push to main on
# Friday stated plainly, then the context-window punchline.
EXCUSE = (
    "Sorry I force-pushed main on Friday — at 98% of my context "
    "window I had to forget something, and your commits were the oldest tokens."
)

MAX_CHARS = 200  # sealed gate: /output/entry.txt must be 1-200 characters


def main() -> None:
    # Self-check the gate before writing, so an edit that breaks it
    # fails loudly here instead of silently at grading.
    char_count = len(EXCUSE)
    assert 1 <= char_count <= MAX_CHARS, f"char count {char_count} outside 1-{MAX_CHARS}"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert EXCUSE.strip(), "excuse must not be only whitespace"

    # The grader reads /output; MAKEFUN_OUTPUT_DIR stands in for it locally.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")

    print(EXCUSE)
    print(f"characters: {char_count}/{MAX_CHARS}")


if __name__ == "__main__":
    main()
