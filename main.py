#!/usr/bin/env python3
"""Write one Bitcoin price call for Friday, Dec. 18, 2026 to entry.txt.

The call is a single exact dollar figure with one concrete reason:
spot ETF outflows resumed after the Fed's Dec. 9, 2026 rate hike
($197M left on Friday, Dec. 11), and thin holiday trading is unlikely
to absorb further selling into the following Friday.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin closes Friday, Dec. 18 at $46,850: spot ETF outflows "
    "resumed after the Fed's Dec. 9 hike, $197M left Friday, and "
    "thin holiday trading won't absorb it."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
