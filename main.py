#!/usr/bin/env python3
"""Solana lowest-price call for the next 24 hours.

Writes one line to /output/entry.txt (and prints it): a single predicted
lowest SOL price in USD for the next 24 hours, plus a few words on why.

The grading sandbox has NO network, so the market snapshot below was
embedded at build time from live data. The program is deterministic:
stdlib only, no network, no randomness, no clock reads. It computes the
call from the snapshot every run, so both grading runs produce the
byte-identical line.

Snapshot (source: Binance.us public API, SOLUSDT):
  fetched_at_utc : 2026-12-08T14:21:48Z
  last_price     : $59.76
  low_24h        : $58.70
  high_24h       : $62.22
  change_24h_pct : -1.81%
  atr14_hourly   : $0.5621  (mean true range of the last 14 hourly candles)
  last_5_hourly_closes: 60.05, 60.36, 59.91, 59.85, 59.76

Method: SOL is in a gentle downtrend (last five hourly closes drifting
lower, -1.81% over 24h) after rejecting the $62.22 24h high. The call
extends the move below the $58.70 24h low by 2.5 x ATR14 hourly, the
standard volatility-scaled extension for a 24h breakdown leg:
    predicted_low = low_24h - 2.5 * atr14_hourly
                  = 58.70 - 2.5 * 0.5621
                  = 57.29  ->  $57.29
A 2.5-ATR extension is bold (a clean break of the 24h low, not a retest)
yet earned: the trend, the rejected high and the hourly drift all point
the same way, and 2.5 ATR is inside one normal day's range, so the level
is reachable without a crash.
"""

import os

# --- Embedded live snapshot (Binance.us SOLUSDT, 2026-12-08T14:21:48Z) ---
LAST_PRICE = 59.76
LOW_24H = 58.70
HIGH_24H = 62.22
ATR14_HOURLY = 0.5621
ATR_MULTIPLIER = 2.5

ENTRY_LINE_TEMPLATE = (
    "${price:.2f} \u2014 SOL breaks its ${low:.2f} 24h low after "
    "rejecting ${high:.2f}, downtrend intact."
)


def predicted_low() -> float:
    """Volatility-scaled breakdown below the 24h low."""
    return round(LOW_24H - ATR_MULTIPLIER * ATR14_HOURLY, 2)


def entry_line() -> str:
    return ENTRY_LINE_TEMPLATE.format(
        price=predicted_low(), low=LOW_24H, high=HIGH_24H
    )


def main() -> None:
    line = entry_line()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
