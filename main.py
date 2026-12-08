"""Daily Solana Research Formula — make.fun entry program.

Writes the competition entry text to /output/entry.txt.
Python 3.13, standard library only. No network, no clock, no file reads
outside this program; output is fully deterministic.
"""

import os

ENTRY = (
    "DAILY SOLANA RESEARCH FORMULA \u2014 06:00 UTC, cron + Python.\n"
    "1 PULL: Helius RPC (tx, new mints), Birdeye price/volume, "
    "Jupiter quotes, Santiment sentiment.\n"
    "2 SCORE: z-score vs 30-day baseline; flag SOL \u00b15%/24h, "
    "volume >2\u00d7 7d median, mints +50% WoW, whale tx >$1M.\n"
    "3 CONFIRM: alert only if 2 of 3 agree (price, on-chain, sentiment).\n"
    "4 ALERT: Telegram; P1 whale/price break \u2192 #alerts + SMS now; "
    "P2 \u2192 GPT-4o digest 18:00 UTC. Dedupe by signal hash, "
    "4h cooldown/key.\n"
    "5 SURVIVE: SQLite log; rate-limit \u2192 cache + 3\u00d7 backoff; "
    "missing feed \u2192 page on-call, freeze alerts, never guess. "
    "Same loop Sundays."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
