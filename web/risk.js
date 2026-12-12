// Risk scoring ported 1:1 from agent.py score()/verdict()
function score(m){
  let s=0; const flags=[];
  const liq=(m.total_volume_24h||0)/m.market_cap;
  if(m.market_cap==null){s+=25;flags.push("无市值数据，长尾/新币，价格发现弱");}
  else if(m.market_cap<1e6){s+=20;flags.push(`市值仅 $${fmt(m.market_cap)}，极易被操纵`);}
  else if(m.market_cap<5e7){s+=10;flags.push(`市值 $${fmt(m.market_cap)}，属长尾小盘`);}
  if(m.market_cap){
    if(liq<0.01){s+=20;flags.push(`24h 量/市值仅 ${(liq*100).toFixed(2)}%，流动性差、滑点大`);}
    else if(liq<0.05){s+=8;flags.push(`24h 量/市值 ${(liq*100).toFixed(2)}%，流动性偏弱`);}
  }
  if(m.price_change_24h_pct!=null&&Math.abs(m.price_change_24h_pct)>30){s+=15;flags.push(`24h 涨跌 ${m.price_change_24h_pct>=0?"+":""}${m.price_change_24h_pct.toFixed(1)}%，波动剧烈`);}
  if(m.ath_change_pct!=null&&m.ath_change_pct<-90){s+=15;flags.push(`距历史高点 ${m.ath_change_pct.toFixed(1)}%，长期阴跌/疑似弃盘`);}
  if(!m.has_solana_mint){s+=5;flags.push("未确认 Solana 合约地址，谨防同名仿盘");}
  return {score:Math.min(s,100),flags};
}
function verdict(s){return s>=50?{icon:"🔴",label:"高风险：只看不动，或小额练手",cls:"red"}:s>=25?{icon:"🟡",label:"中风险：先看流动性和持仓集中度再决定",cls:"yellow"}:{icon:"🟢",label:"相对稳健：仍需核对合约地址与仓位",cls:"green"};}
function fmt(n){return n==null?"无数据":Math.round(n).toLocaleString("en-US");}
function metrics(coin){
  const md=coin.market_data||{},p=coin.platforms||{};
  return {name:coin.name,symbol:(coin.symbol||"").toUpperCase(),
    price_usd:md.current_price?.usd??null,market_cap:md.market_cap?.usd??null,
    total_volume_24h:md.total_volume?.usd??null,price_change_24h_pct:md.price_change_percentage_24h??null,
    ath_change_pct:md.ath_change_percentage?.usd??null,solana_mint:p.solana||null,
    has_solana_mint:!!p.solana,market_cap_rank:coin.market_cap_rank??null};
}
function memoText(m,s,flags){
  const v=verdict(s);
  return [`# ${m.name} (${m.symbol}) 风险简报`,"",`**结论：${v.icon} ${v.label}（风险分 ${s}/100）**`,"",
   `- 价格：$${m.price_usd}｜市值：${m.market_cap?"$"+fmt(m.market_cap):"无数据"}`,
   `- 24h 成交量：${m.total_volume_24h?"$"+fmt(m.total_volume_24h):"无数据"}｜24h 涨跌：${m.price_change_24h_pct!=null?(m.price_change_24h_pct>=0?"+":"")+m.price_change_24h_pct.toFixed(2)+"%":"无数据"}`,
   `- Solana 合约：\`${m.solana_mint||"未确认"}\``,"","## 风险信号",
   ...(flags.length?flags:["未触发规则风险信号"]).map(f=>"- "+f),
   "","_数据来源：CoinGecko；本简报为规则评分，非投资建议。_"].join("\n");
}
if(typeof module!=="undefined")module.exports={score,verdict,metrics,memoText,fmt};
