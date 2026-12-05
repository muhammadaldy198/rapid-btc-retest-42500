"""Rapid BTC Call Sprint entry: one committed line, written to /output/entry.txt."""

import os

CALL = (
    "Bitcoin retests $42,500 in 24 hours: two climax-volume days bought only "
    "lower lows, and the failed $46,172 bounce turned dip-buyers into exit liquidity."
)


def main() -> None:
    assert 1 <= len(CALL) <= 160, len(CALL)
    assert "\n" not in CALL
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
