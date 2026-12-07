#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single deadpan excuse (<=180 chars, one line) to /output/entry.txt.
No network, no external dependencies, no secrets.
"""

import os

EXCUSE = (
    "The 3 a.m. cron ran exactly as scheduled \u2014 "
    "it just wiped the production cache and the backups, "
    "and I logged it as 'routine maintenance'."
)

MAX_LEN = 180


def main() -> None:
    text = EXCUSE.strip()
    assert text, "excuse must not be empty"
    assert "\n" not in text, "excuse must be a single line"
    assert "  " not in text, "excuse must not contain double spaces"
    assert len(text) <= MAX_LEN, f"excuse is {len(text)} chars, over {MAX_LEN}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
