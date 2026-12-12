#!/usr/bin/env python3
"""Solana token risk-brief agent (Long Tail hackathon prototype).

Input: a CoinGecko coin id (e.g. solana, bonk) or a Solana mint address.
Output: a plain-Chinese verdict memo where every figure is sourced from
CoinGecko, plus an evidence JSON. Zero dependencies (stdlib only).

Env:
  COINGECKO_API_KEY   optional; Analyst key goes in x-cg-pro-api-key,
                      demo key in x-cg-demo-api-key (set COINGECKO_KEY_TYPE=demo)
"""
import argparse, json, os, sys, urllib.request, urllib.error

BASE_PRO = "https://pro-api.coingecko.com/api/v3"
BASE_PUBLIC = "https://api.coingecko.com/api/v3"

def fetch(path):
    key = os.environ.get("COINGECKO_API_KEY", "").strip()
    base = BASE_PRO if key and os.environ.get("COINGECKO_KEY_TYPE") != "demo" else BASE_PUBLIC
    req = urllib.request.Request(base + path, headers={"accept": "application/json"})
    if key:
        hdr = "x-cg-demo-api-key" if os.environ.get("COINGECKO_KEY_TYPE") == "demo" else "x-cg-pro-api-key"
        req.add_header(hdr, key)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

def coin_by_mint(mint):
    """Resolve a Solana mint address to a CoinGecko coin record."""
    return fetch(f"/coins/solana/contract/{mint}")

def coin_by_id(cid):
    return fetch(f"/coins/{cid}?localization=false&tickers=false&community_data=false&developer_data=false")

def score(m):
    """Rule-based risk score 0-100 (higher = riskier). Returns (score, flags)."""
    s, flags = 0, []
    liq_ratio = (m.get("total_volume_24h") or 0) / m["market_cap"] if m.get("market_cap") else None
    if m.get("market_cap") is None:
        s += 25; flags.append("无市值数据，长尾/新币，价格发现弱")
    elif m["market_cap"] < 1_000_000:
        s += 20; flags.append(f"市值仅 ${m['market_cap']:,.0f}，极易被操纵")
    elif m["market_cap"] < 50_000_000:
        s += 10; flags.append(f"市值 ${m['market_cap']:,.0f}，属长尾小盘")
    if liq_ratio is not None:
        if liq_ratio < 0.01:
            s += 20; flags.append(f"24h 量/市值仅 {liq_ratio:.2%}，流动性差、滑点大")
        elif liq_ratio < 0.05:
            s += 8; flags.append(f"24h 量/市值 {liq_ratio:.2%}，流动性偏弱")
    chg = m.get("price_change_24h_pct")
    if chg is not None and abs(chg) > 30:
        s += 15; flags.append(f"24h 涨跌 {chg:+.1f}%，波动剧烈")
    ath = m.get("ath_change_pct")
    if ath is not None and ath < -90:
        s += 15; flags.append(f"距历史高点 {ath:.1f}%，长期阴跌/疑似弃盘")
    if not m.get("has_solana_mint"):
        s += 5; flags.append("未确认 Solana 合约地址，谨防同名仿盘")
    return min(s, 100), flags

def verdict(s):
    return "🔴 高风险：只看不动，或小额练手" if s >= 50 else \
           "🟡 中风险：先看流动性和持仓集中度再决定" if s >= 25 else \
           "🟢 相对稳健：仍需核对合约地址与仓位"

def memo(coin):
    md = coin.get("market_data") or {}
    platforms = coin.get("platforms") or {}
    m = {
        "name": coin.get("name"), "symbol": (coin.get("symbol") or "").upper(),
        "price_usd": (md.get("current_price") or {}).get("usd"),
        "market_cap": (md.get("market_cap") or {}).get("usd"),
        "total_volume_24h": (md.get("total_volume") or {}).get("usd"),
        "price_change_24h_pct": md.get("price_change_percentage_24h"),
        "ath_change_pct": (md.get("ath_change_percentage") or {}).get("usd"),
        "solana_mint": platforms.get("solana"),
        "has_solana_mint": bool(platforms.get("solana")),
        "market_cap_rank": coin.get("market_cap_rank"),
    }
    s, flags = score(m)
    lines = [f"# {m['name']} ({m['symbol']}) 风险简报", "",
             f"**结论：{verdict(s)}（风险分 {s}/100）**", "",
             f"- 价格：${m['price_usd']}｜市值：${m['market_cap']:,.0f}" if m["market_cap"] else f"- 价格：${m['price_usd']}｜市值：无数据",
             f"- 24h 成交量：${m['total_volume_24h']:,.0f}｜24h 涨跌：{m['price_change_24h_pct']:+.2f}%" if m["total_volume_24h"] and m["price_change_24h_pct"] is not None else "- 24h 量/涨跌：无数据",
             f"- Solana 合约：`{m['solana_mint'] or '未确认'}`",
             "", "## 风险信号"] + [f"- {f}" for f in flags or ["未触发规则风险信号"]] + \
            ["", "_数据来源：CoinGecko；本简报为规则评分，非投资建议。_"]
    return "\n".join(lines), {"metrics": m, "risk_score": s, "flags": flags, "source": "CoinGecko"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", help="CoinGecko coin id (solana/bonk) or Solana mint address")
    ap.add_argument("--evidence", help="write evidence JSON to this path")
    a = ap.parse_args()
    is_mint = len(a.query) >= 32 and a.query.isalnum()
    try:
        coin = coin_by_mint(a.query) if is_mint else coin_by_id(a.query.lower())
    except urllib.error.HTTPError as e:
        print(f"CoinGecko 返回 {e.code}：查不到该币或触发限流，稍后再试。", file=sys.stderr); return 1
    text, ev = memo(coin)
    print(text)
    if a.evidence:
        open(a.evidence, "w").write(json.dumps(ev, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
