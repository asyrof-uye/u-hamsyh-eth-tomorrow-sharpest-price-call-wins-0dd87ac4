#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — entry program.

Writes the single sharpest ETH call for 10 Dec 2026 to /output/entry.txt.
Deterministic: fixed text, no randomness, no network.
"""

import os

ENTRY = (
    "ETH sinks below $1,407 tomorrow as $991M of ether ETF outflows in 15 sessions "
    "keeps selling \u2014 invalidated by any close above $1,467."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print("chars:", len(ENTRY))


if __name__ == "__main__":
    main()

# Grounding (9 Dec 2026, ~07:15 WIB): ETH ~$1,433 (Finnhub 1,434.57 USDT
# 00:13 UTC; CoinGecko/CoinGlass ~$1,432-1,434). 24h range $1,406-$1,467;
# 8 Dec low $1,407, 24h high $1,467, down ~14% over 7 days. Direction:
# bearish break of the 8 Dec low; invalidation is a close above the 24h
# high, which would prove the breakdown thesis wrong.
# v3: catalyst replaced with an evidenced, independent driver — US spot
# ether ETFs: 15 straight sessions of net outflows totalling ~$991M
# (Farside/SoSoValue via KuCoin, LinkedIn/Crypto Daily Dose, 8 Dec 2026;
# Dec 8 session -$33.6M). Also verified: FOMC decision today 9 Dec 2pm ET,
# 25bp hike ~95% priced (kept as backup catalyst, not used — the hike is
# largely priced in, the ETF bleed is ETH-specific and already realized).
# v1 kept in git history (commit 573bd0a) if v3 sims worse.
