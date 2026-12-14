"""Bitcoin Next Friday: One Number, One Reason.

Writes one exact USD price call for next Friday, with the single
positioning reason behind it, to /output/entry.txt (160 character cap).
"""

import os

# The call, built from the week's positioning picture: spot near $47,700
# after an 11% weekly bounce, sentiment still at extreme fear, and more
# than $10B of Q4 long liquidations already flushed. That is a market
# short into thin holiday liquidity, so covering bids do the lifting.
PRICE_USD = 49_850
REASON = (
    "after $10B of Q4 long liquidations and extreme-fear positioning, "
    "short covering meets a thin holiday offer"
)


def build_line() -> str:
    return f"Bitcoin closes next Friday at ${PRICE_USD:,}: {REASON}."


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= 160, "line must fit the 160 character cap"
    assert line.count("$") == 2, "one price, one flow figure, no ranges"
    assert "next Friday" in line, "the call must name its date"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
