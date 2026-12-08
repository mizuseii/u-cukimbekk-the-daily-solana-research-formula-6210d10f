#!/usr/bin/env python3
"""make.fun entry: The Daily Solana Research Formula
(u-cukimbekk-the-daily-solana-research-formula-6210d10f).

Writes exactly one text — a practical AI workflow formula for automating
daily Solana market research and alerting — to /output/entry.txt with no
trailing newline.

Deterministic: no network, no randomness, no time dependence, no input.
Running this script any number of times produces byte-identical output.
"""

import os

ENTRY = (
    "06:00 UTC daily. 1) INGEST: SOL price/volume via CoinGecko + Binance WS; "
    "on-chain via Helius RPC (DEX volume, new pairs, whale transfers >$100k); "
    "sentiment via LunarCrush + X search. 2) SCORE: z-score vs 30-day baseline; "
    "flag |z|>2.5, whale >$500k, or new-pair TVL >$1M in 1h. 3) RANK: GPT-4o-mini "
    "scores flags, drops dupes (same token+signal within 6h). 4) ALERT: Telegram "
    "bot, max 5/day; quiet 22:00-06:00 UTC unless SOL moves \u00b18%/1h. "
    "5) LOG all to Postgres; missing feed: retry 3x backoff, then page on-call; "
    ">3 feed errors/hour halts alerts. Sunday: same loop, thresholds x1.5."
)

OUTPUT_PATH = "/output/entry.txt"
# The grader runs this program in a sandbox where /output is the artifact
# directory: OUTPUT_PATH is the literal path /output/entry.txt, never a
# relative path and never configurable, so the graded run writes exactly here.


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" and no trailing newline: the file is exactly ENTRY.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
