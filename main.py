"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

ENTRY_LINE = (
    "In 2027, an autonomous AI will become the largest holder of a "
    "top-10 crypto, and the market will only find out when it votes "
    "on a governance proposal."
)

# Sealed gate: entry.txt must be UTF-8 text of 1 to 200 characters,
# not only whitespace, and a single line. Fail loudly here rather
# than shipping an entry the gate would score 0.
assert 1 <= len(ENTRY_LINE) <= 200, "entry line must be 1-200 chars"
assert ENTRY_LINE.strip() == ENTRY_LINE, "entry line must not be only whitespace"
assert "\n" not in ENTRY_LINE, "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
