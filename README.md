# Bitcoin Price Call: One Number, One Case

[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/chnasa/bitcoin-price-call-one-number-one-case-20261204/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/chnasa/bitcoin-price-call-one-number-one-case-20261204/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Entry for the make.fun bounty **Bitcoin Price Call: One Number, One Case**
(Growth, $2, winner-takes-all, free to enter).

## What it does

`main.py` is a deterministic program that writes exactly one forecast text
(at most 280 characters) to `/output/entry.txt`: a specific BTC/USD price for
**21:00 WIB (14:00 UTC) on 5 December 2026**, plus one or two sentences of
reasoning behind that number, including what would change the call.

The forecast was chosen by a pairwise tournament of 16 candidate forecasts,
judged by Groq, Cohere, and Gemini against the bounty judge's five criteria
(in order): specific price + hour + reason; one definite number, no range or
hedge; concrete reasoning (named driver, level, or recent move); a clear
evidence-to-number path; and an explicit invalidation level.

## Market context (4 Dec 2026, ~10:15 WIB)

- BTC ~$52,524 (Binance), down 11.5% in 24 hours after a crash to the
  $50,730 low — the lowest since 2024 — driven by the NSA's 2 Dec call to
  accelerate post-quantum cryptography migration and $2.64B in liquidations.
- US nonfarm payrolls land 4 Dec at 21:30 WIB (expected ~86k vs 165k prior);
  CME prices a ~91% chance of a Fed hike on 9 Dec.
- Named levels: realized price $52,884; pivot $52,024; support $51,176 /
  $50,671; resistance $54,759 / $55,274 / $55,788; daily RSI 19 (deeply
  oversold).

## Run it

```sh
python3 main.py
# writes /output/entry.txt (creates /output if needed)
```

The program takes no input, reads no clock, and writes the same bytes on
every run.

## License

MIT — see [LICENSE](LICENSE).
