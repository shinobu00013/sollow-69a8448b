# SOL Low — Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/shinobu00013/sollow-69a8448b/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/shinobu00013/sollow-69a8448b/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the [make.fun bounty "Prediction: Solana's Lowest Price in the Next 24 Hours"](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

## What it does

`main.py` (Python 3.13, stdlib only, no network, no randomness, no clock)
writes one short line to `/output/entry.txt`: a single predicted lowest SOL
price in USD for the next 24 hours, plus a few words on why.

## The call

**$57.29 — SOL breaks its $58.70 24h low after rejecting $62.22, downtrend intact.**

## Method

The grading sandbox has no network, so the program computes from a live
market snapshot embedded at build time (Binance.us SOLUSDT,
2026-12-08T14:21:48Z): last $59.76, 24h low $58.70, 24h high $62.22,
−1.81% over 24h, ATR14 hourly $0.5621.

SOL is drifting lower (last five hourly closes: 60.05 → 60.36 → 59.91 →
59.85 → 59.76) after rejecting the $62.22 24h high. The call extends the
move below the $58.70 24h low by 2.5 × ATR14 hourly:

```
predicted low = 58.70 − 2.5 × 0.5621 = 57.29 → $57.29
```

A clean break of the 24h low, not a retest — bold, but earned: trend,
rejected high and hourly drift all point the same way, and 2.5 ATR sits
inside one normal day's range, so the level is reachable without a crash.

## Run

```sh
python3 main.py
# writes /output/entry.txt and prints the line
```

## License

MIT — see [LICENSE](LICENSE).
