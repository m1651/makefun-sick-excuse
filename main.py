#!/usr/bin/env python3
"""Write one funny one-line excuse for calling in sick to work.

Entry for the make.fun competition
"One Line: The Funniest Excuse for Calling in Sick".
The gate requires UTF-8 text of 1 to 160 characters, one line.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry boss, I can't come in — my immune system unionized "
    "overnight, went on strike, and my 102° fever is on the picket "
    "line demanding soup and blankets."
)


def main() -> None:
    # Self-check: exactly one line, within the 1-160 character gate.
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    assert 1 <= len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} chars, gate is 1-160"
    assert EXCUSE.strip(), "excuse must not be only whitespace"

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
