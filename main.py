#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off.

Writes one line -- the funniest one-line office joke -- to
/output/entry.txt.

The joke is a fixed string: the program is deterministic and takes
no input. It writes the text with no trailing newline so the file
holds exactly the one line, within the competition's 1-200 character
gate.
"""

from pathlib import Path

JOKE = "My manager's 'quick question' now comes with its own calendar invite."


def main() -> None:
    # The gate refuses anything outside 1-200 characters or only
    # whitespace, so check the line before writing it.
    if not 1 <= len(JOKE) <= 200 or not JOKE.strip():
        raise SystemExit("joke fails the 1-200 character gate")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
