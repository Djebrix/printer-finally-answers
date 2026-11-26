#!/usr/bin/env python3
"""The Printer Finally Answers entry: writes exactly one line to entry.txt.

Stdlib only, no network, deterministic.
"""

import os

LINE = "ERROR 51: paper jam in tray 2. I have fed 41,209 sheets, taken 312 thumps, heard zero thank-yous. You are the jam."


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
