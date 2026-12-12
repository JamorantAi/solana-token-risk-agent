# Solana Token Risk-Brief Agent（中文风险简报）

Superteam × CoinGecko Long Tail AI Agents 参赛原型。输入币名 id 或 Solana 合约地址，
输出中文大白话结论（红/黄/绿 + 风险分）+ 每个数字都标注 CoinGecko 来源的证据 JSON。

## 跑起来（零依赖，Python 3）
```bash
python3 agent.py bonk
python3 agent.py DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263 --evidence evidence.json
python3 tests/test_agent.py
```

## CoinGecko 用法
- `/coins/{id}` 与 `/coins/solana/contract/{mint}`：价格、市值、24h 量/涨跌、距 ATH、Solana 合约核对。
- 免费 Analyst API key 到手后：`COINGECKO_API_KEY=... python3 agent.py bonk`（自动走 pro 域名）。

## Solana 用法
- 合约地址直查（防同名仿盘）；收款地址只用于 Superteam 领奖，不触碰私钥。
- Web UI：`web/index.html`（纯前端，CoinGecko 公开 API + 离线演示兜底，导出 .md/.json）；
  `python3 -m http.server --directory web` 后打开 localhost。演示脚本与提交草稿见 `DEMO_AND_SUBMISSION.md`。
- 公开演示：仓库 Settings → Pages → Deploy from branch → main /docs，链接即 `https://jamorantai.github.io/<repo>/`（纯前端公开 API + 离线兜底，不含任何 key）。下一步：3 分钟演示视频（提交截止北京时间 12-16 07:59）。
