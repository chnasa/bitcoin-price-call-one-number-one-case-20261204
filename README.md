# Bitcoin Price Call: One Number, One Case

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-orange.svg)](https://make.fun/)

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
