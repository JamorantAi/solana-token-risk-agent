# Long Tail — Demo Script & Submission Draft

## 3-minute demo script (EN narration, record screen + voice)
- 0:00 Hook: "Chinese retail users meet Solana long-tail tokens on X and Telegram first — and get rugged by copycat mints and illiquid pools. This agent turns a ticker or mint address into a plain-Chinese risk verdict in seconds."
- 0:20 Live: open web UI, click BONK example → green verdict, risk score, sourced figures (price, market cap, 24h volume, ATH distance, Solana mint). Point out every number comes from CoinGecko.
- 0:55 Contract check: paste the BONK mint address → same verdict, mint verified on Solana. "Paste the contract you were given; if it doesn't resolve, that's your first red flag."
- 1:30 Red case: offline demo / a tiny illiquid token → red verdict, flags explained in Chinese (tiny market cap, volume/market-cap liquidity ratio, violent 24h move, deep ATH drawdown, unconfirmed mint).
- 2:10 Evidence export: download .md brief + .json evidence file. "Shareable, auditable, every figure sourced."
- 2:35 How it works: CoinGecko `/coins/{id}` + `/coins/solana/contract/{mint}`, deterministic rule scoring (no black box), Analyst API key supported server-side in the Python agent; pure-frontend web demo uses the public API with offline fallback.
- 2:55 Close: "Built for the Chinese-speaking long tail: verdict first, evidence attached, never investment advice."

## Submission draft (Superteam Earn, AI Agents track)
**Title:** Solana Token Risk-Brief Agent — Chinese verdicts with CoinGecko evidence

**Description:**
Chinese-speaking retail users discover Solana long-tail tokens through social feeds, where copycat mints and illiquid pools are common and English dashboards don't give a clear go/no-go. This agent accepts a ticker or a Solana mint address and returns a plain-Chinese verdict — red/yellow/green plus a 0–100 risk score — with every figure sourced from CoinGecko and an exportable evidence file (Markdown brief + JSON).

**How it uses CoinGecko:** `/coins/{id}` for market data and `/coins/solana/contract/{mint}` to resolve and verify the Solana mint (anti-copycat check). Metrics: price, market cap & rank, 24h volume, 24h change, distance from ATH, confirmed Solana contract. The Python agent accepts the free Analyst API key (`x-cg-pro-api-key`); the web demo runs pure-frontend on the public API with an offline snapshot fallback so judges can always reproduce it.

**Scoring (deterministic, explainable):** market-cap tier, 24h volume/market-cap liquidity ratio, |24h change| > 30%, ATH drawdown < −90%, unconfirmed mint. Each flag is printed in Chinese with its number — no black box, no investment advice.

**Solana integration:** mint-address-first workflow; verdict only trusts a token whose Solana contract resolves via CoinGecko.

**Links:** GitHub repo (JamorantAi) · live demo (static web/) · demo video ≤3 min.
**Team:** Tra Young (@JamorantAi), indie developer, China.
