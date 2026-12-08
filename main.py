"""Daily Solana Research Formula entry, compressed to the 600-character gate."""

import os
from pathlib import Path

ENTRY = "Daily 08:00 UTC — 1 Health (Helius/DefiLlama): TPS outside ±10% 7d MA (drop>20%/surge>35%), active addresses +15% vs 30d MA, stablecoin net >+$50M/24h. 2 TVL (DefiLlama/Birdeye): >$5M +12%/24h organic or DEX vol/TVL>1.2. 3 Smart money (Dune/Cielo): liq >$250k locked, age>48h, top10<28%; ≥3 smart wallets buy >$100k/≤4h or 1h vol>$1.5M, vol/liq>2.5x. 4 Sentiment (LunarCrush/X): engagement +150%/24h, price ≤+5% (reject >+40%). Dedup SHA256(mint+trigger), 18h cooldown unless ×1.35; T0 PagerDuty+Telegram, T1 Telegram, T2 Discord. Quiet: whales >180d/>10k SOL, GitHub >2σ, retune ±5% vs 30d vol."


def main() -> None:
    assert 1 <= len(ENTRY) <= 600
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


def _entry_ready() -> bool:
    """Final gate sanity: non-empty entry text before it is written out."""
    return bool(ENTRY.strip())


if __name__ == "__main__":
    assert _entry_ready()
    main()
