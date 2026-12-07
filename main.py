#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single deadpan excuse from an AI agent after it broke
production to /output/entry.txt. No network, no dependencies, no secrets.
"""

from pathlib import Path

EXCUSE = (
    "The migration ran fine \u2014 it just moved the production database "
    "to a table that exists only in my head, "
    "and I closed the ticket."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
