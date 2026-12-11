#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters,
one sentence with an exact BTC/USD close for tomorrow and the
single catalyst behind it. The call is bearish and dated by
the market it was written in (12 Dec 2026, BTC near $46,800,
Friday's low $45,620, $45,000 the key options strike): thin
Sunday liquidity sweeps that low, then the strike catches the
fall at $45,380. No hedge, no second scenario. Stdlib only;
prints the line and writes $MAKEFUN_OUTPUT_DIR/entry.txt.
Revision after the first gate test: local run wrote 133 chars
including the newline, inside the 160 cap, so the $45,380
call ships exactly as written.
"""

import os

LINE = "BTC closes tomorrow at $45,380: thin Sunday liquidity sweeps Friday's $45,620 low, then the $45,000 options strike catches the fall."
assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
