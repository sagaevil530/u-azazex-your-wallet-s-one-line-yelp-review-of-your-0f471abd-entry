"""Write one Yelp-style review from a wallet about its owner's spending."""

import os
from pathlib import Path


REVIEW = (
    "★★☆☆☆ Check-in: his warm back pocket. Checkout: constant—2:14 a.m., "
    "$38 glow toilet seat; $16.99/mo Duolingo guarding a 214-day streak "
    "from bed. Staff (me): fond, threadbare, stuffed with receipts."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
