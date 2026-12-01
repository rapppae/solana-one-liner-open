# solana-one-liner-open entry: one fixed line pitching Solana as a network.
# The line is the entry. A fixed string means both runs write
# identical bytes: no network, no randomness, no time dependence.
# The grader reads exactly the bytes in /output/entry.txt.
# The pitch is the network itself: what it does (send money, collect
# art, play games), who it is for (anyone, first-timers included),
# what it enables (pennies, seconds, ownership) — never the coin.

import os
from pathlib import Path

LINE = (
    "Solana is a super-fast blockchain where sending money, collecting art, "
    "or playing games costs pennies and settles in seconds — the internet, "
    "but you actually own a piece of it."
)

# The gate allows 1-200 characters on a single line: fail loudly here
# instead of ever writing an over-long or multi-line entry.
assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, cap is 200"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
