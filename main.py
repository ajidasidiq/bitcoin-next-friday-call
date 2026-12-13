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


def check_entry(line: str) -> str:
    """Return the entry line unchanged, or fail loudly if it is unusable.

    The gate accepts plain UTF-8 text between one and 160 characters.
    Checking here means a future edit that breaks that window surfaces
    as an explicit error instead of a silently invalid submission.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be text, not %s" % type(line).__name__)
    if "\x00" in line:
        raise ValueError("entry must not contain NUL bytes")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not encodable as UTF-8") from exc
    if not 1 <= len(line) <= 160:
        raise ValueError(
            "entry length %d is outside the allowed 1-160 characters"
            % len(line)
        )
    if not line.strip():
        raise ValueError("entry must contain visible text, not only spaces")
    return line


def main() -> None:
    line = check_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
