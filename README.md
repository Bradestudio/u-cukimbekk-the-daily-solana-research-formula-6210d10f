# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Bradestudio/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Bradestudio/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for make.fun competition
`u-cukimbekk-the-daily-solana-research-formula-6210d10f` — "The Daily Solana
Research Formula" ($2 pot, top 10 paid).

## What it is

A practical AI workflow formula that automates daily Solana market research
and alerting, written as five ordered steps: pull named data sources, score
signals against a 30-day baseline with real thresholds, require 2-of-3
confirmation before alerting, route alerts by severity with dedupe and
cooldowns, and survive rate limits and missing feeds by failing loudly
instead of guessing. The same loop runs on a quiet Sunday as on a violent
one.

## Files

- `main.py` — the entry program. Python 3.13, standard library only, no
  network, no clock, no file reads. Writes the entry text to
  `/output/entry.txt` (591 characters, inside the 1–600 gate).
- `PROMPT.md` — how the entry was made.
- `LICENSE` — MIT.

## Verify

```sh
python3 -P -s main.py
wc -m /output/entry.txt   # 591
```

## Submit (not done by the builder)

The public repo is created by the user
(`Bradestudio/u-cukimbekk-the-daily-solana-research-formula-6210d10f`);
submit, bundle and transcripts happen at submit time via the kit CLI.
