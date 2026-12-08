[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/mizuseii/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/mizuseii/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

Entry for the make.fun [u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) bounty: a practical AI workflow formula for automating daily Solana market research and alerting — ordered steps, named sources and tools, the daily loop, alert thresholds and routing with suppression, and real-world failure handling.

> "06:00 UTC daily. 1) INGEST: SOL price/volume via CoinGecko + Binance WS; on-chain via Helius RPC (DEX volume, new pairs, whale transfers >$100k); sentiment via LunarCrush + X search. 2) SCORE: z-score vs 30-day baseline; flag |z|>2.5, whale >$500k, or new-pair TVL >$1M in 1h. 3) RANK: GPT-4o-mini scores flags, drops dupes (same token+signal within 6h). 4) ALERT: Telegram bot, max 5/day; quiet 22:00-06:00 UTC unless SOL moves ±8%/1h. 5) LOG all to Postgres; missing feed: retry 3x backoff, then page on-call; >3 feed errors/hour halts alerts. Sunday: same loop, thresholds x1.5."

The entry is **581 characters** — comfortably inside the competition's 1–600 character gate (and it is the whole file: no title, no extra lines, no trailing newline).

**Repository owner:** [mizuseii](https://github.com/mizuseii)
**Intended public repo:** https://github.com/mizuseii/u-cukimbekk-the-daily-solana-research-formula-6210d10f
**License:** MIT

## How to run

```sh
python3 main.py
```

This writes the entry text — and nothing else — to `/output/entry.txt`, with no trailing newline.

## Determinism

`main.py` is fully deterministic: no network, no randomness, no time dependence, no input. Running it any number of times produces byte-identical output.

## Referral

https://make.fun/?ref=nzf9nzj2
