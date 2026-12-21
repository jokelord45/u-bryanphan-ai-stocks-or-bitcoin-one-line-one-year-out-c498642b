"""AI Stocks or Bitcoin: One Line, One Year Out.

Writes one committed prediction (<=180 characters) to /output/entry.txt.
The call: Bitcoin, because AI equities are financing an enormous,
fast-depreciating GPU build-out before its returns are proven, while
Bitcoin's supply schedule cannot be diluted by management, capex, or
share issuance -- the one mine that can never issue shares.
"""

import os

ENTRY = (
    "Bitcoin will outperform AI stocks over the next 12 months: AI sells "
    "shovels on credit before the gold is proven; Bitcoin is the one "
    "mine that can never issue shares."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "AI stocks" in ENTRY and "Bitcoin" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
