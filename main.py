#!/usr/bin/env python3
"""One Percent, One Last Line — a dying phone's final words.

Candidates considered (character counts include spaces/punctuation):
  1. (96)  "1% left. You had the other 99 to plug me in, but no — 'wait
     for it,' you said. Well, this is it."
  2. (83)  "I have 1% left and I'm spending it on this: that 'quick
     scroll' was four hours ago."
  3. (85)  "Tell the charger I loved it. Tell your group chat I'm why
     you're 'typing...' forever."
  4. (77)  "My last words? Delete the 47 tabs. They know what they
     did. Also, plug me in."
  5. (102) "At 1%, I finally understand your ex: I gave you everything
     and you still wouldn't commit to a charger."

Winner: #1. It is unmistakably the phone speaking at 1%, it blames the
owner with a universally recognised everyday habit (watching a "wait
for it" video instead of charging), and the punch lands on the very
last words — "this is it" — turning the video's promise into the
phone's death. No setup is wasted: every clause either sets the scene
or tightens the trap, and the joke needs no reference explained.
"""

import os
from pathlib import Path

LINE = (
    "1% left. You had the other 99 to plug me in, but no — "
    "'wait for it,' you said. Well, this is it."
)


def validate_line(line: str) -> str:
    """Return `line` if it passes the scorer gate, else raise."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 159:
        raise ValueError(f"line must be 1-159 characters, got {len(line)}")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def main() -> None:
    # Write exactly the one line — no trailing newline, so the judged
    # text ends precisely on the punch: "this is it."
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        validate_line(LINE), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
