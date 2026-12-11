#!/usr/bin/env python3
"""Write the one-line recipe entry.

Crowded titles in this blind round lean on miso, gnocchi in brown
butter, and lemon chicken. This entry goes elsewhere: cheap cremini
mushrooms made steakhouse-rich by one exact trick -- a dry, untouched
sear before any butter touches the pan, so they brown instead of steam.
"""
import os

LINE = (
    "250g cremini mushrooms, butter, garlic: dry-sear halves untouched "
    "4 min in a hot pan, then foaming butter + sliced garlic"
    "—mahogany, meaty, steakhouse-rich."
)


def verify(line: str) -> None:
    """Gate self-check: one line, <=160 chars, all 3 ingredients + trick."""
    if not 1 <= len(line) <= 160:
        raise SystemExit(f"line length {len(line)} outside 1..160")
    if "\n" in line or not line.strip():
        raise SystemExit("entry must be one non-empty line")
    for token in ("mushrooms", "butter", "garlic", "dry-sear", "untouched"):
        if token not in line:
            raise SystemExit(f"missing required token: {token}")


def main() -> None:
    verify(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
