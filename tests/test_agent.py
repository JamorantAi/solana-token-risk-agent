import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from agent import score, memo

def test_tiny_illiquid_is_high_risk():
    s, flags = score({"market_cap": 200_000, "total_volume_24h": 500,
                      "price_change_24h_pct": 45, "ath_change_pct": -95,
                      "has_solana_mint": False})
    assert s >= 50 and len(flags) >= 4

def test_large_liquid_is_low_risk():
    s, _ = score({"market_cap": 80_000_000_000, "total_volume_24h": 4_000_000_000,
                  "price_change_24h_pct": 2.1, "ath_change_pct": -40,
                  "has_solana_mint": True})
    assert s < 25

def test_memo_has_verdict_and_source():
    coin = {"name": "Bonk", "symbol": "bonk", "market_cap_rank": 60,
            "platforms": {"solana": "DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263"},
            "market_data": {"current_price": {"usd": 0.00002},
                            "market_cap": {"usd": 1_500_000_000},
                            "total_volume": {"usd": 90_000_000},
                            "price_change_percentage_24h": -3.2,
                            "ath_change_percentage": {"usd": -70}}}
    text, ev = memo(coin)
    assert "结论" in text and "CoinGecko" in text and ev["source"] == "CoinGecko"

if __name__ == "__main__":
    test_tiny_illiquid_is_high_risk(); test_large_liquid_is_low_risk(); test_memo_has_verdict_and_source()
    print("3/3 tests passed")
