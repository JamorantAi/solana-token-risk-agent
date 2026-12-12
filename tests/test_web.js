const assert=require("assert");
const {score,verdict,metrics,memoText}=require("../web/risk.js");
// BONK-like: healthy -> green/yellow low
let m={market_cap:166187215,total_volume_24h:18234567,price_change_24h_pct:4.2,ath_change_pct:-71.5,has_solana_mint:true};
let r=score(m);assert(r.score<25,"bonk green "+r.score);assert(verdict(r.score).cls==="green");
// tiny illiquid volatile no-mint -> red
m={market_cap:500000,total_volume_24h:1000,price_change_24h_pct:45,ath_change_pct:-95,has_solana_mint:false};
r=score(m);assert(r.score>=50,"red "+r.score);assert(verdict(r.score).cls==="red");assert(r.flags.length>=4);
// no market cap
r=score({market_cap:null,total_volume_24h:0,has_solana_mint:true});assert(r.score===25);
// metrics + memo
const coin={name:"Bonk",symbol:"bonk",market_cap_rank:68,platforms:{solana:"DezX"},
 market_data:{current_price:{usd:1},market_cap:{usd:2e8},total_volume:{usd:2e7},
 price_change_percentage_24h:1,ath_change_percentage:{usd:-50}}};
const mm=metrics(coin);assert(mm.symbol==="BONK"&&mm.has_solana_mint);
const t=memoText(mm,10,[]);assert(t.includes("风险分 10/100")&&t.includes("CoinGecko"));
console.log("ALL WEB TESTS PASS");
