#!/usr/bin/env python3
"""Write the one-line joke entry for the make.fun bounty."""

import os
from pathlib import Path

LINE = (
    "The robots moved in politely: the kettle boils at 6:58, the vacuum "
    "patrols while I sleep, the commute app says 'leave now' — and I obey "
    "all three."
)


def main() -> None:
    if not 1 <= len(LINE) <= 240:
        raise ValueError(f"Entry must be 1-240 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("Entry must be a single line")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
