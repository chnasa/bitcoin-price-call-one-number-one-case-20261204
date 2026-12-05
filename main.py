#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — make.fun bounty entry.

Writes one forecast text (at most 280 characters) to /output/entry.txt:
a specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026,
plus the reasoning behind that number and what would change the call.

The forecast text below is the winner of a 16-variant pairwise tournament
(judged by Groq + Cohere; Gemini did not run — 429 quota), chosen against
the bounty judge's five criteria: specific price + hour + reason; one
definite number; concrete reasoning; a clear evidence-to-number path; and
an explicit invalidation level. The evidence-to-number path is:
gold divergence proves crypto-specific panic, then a one-third
retracement of the $59,457-$50,730 drop lands on $53,600.

Deterministic: no input, no clock, no randomness — the same bytes on
every run.
"""

import os

# Price rounded to the nearest hundred: $53,600 (one-third retracement).
ENTRY = (
    "$53,600 at 21:00 WIB Dec 5. Gold rose to $3,735 while crypto fell, "
    "showing the selloff was crypto-specific panic, not macro flight; as "
    "the NSA's 'no immediate threat' sinks in, BTC recovers a third of "
    "the $59,457-$50,730 drop. Wrong if $50,730 breaks."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
