# AI Stock Trading Platform v2 — mobile-friendly, paper-only foundation

This is a local web dashboard that can be opened on a PC and, when both devices are on the same trusted network, viewed from an Android browser. It is **not** an always-on cloud service and does not place live broker orders.

## Included now
- Streamlit dashboard with strategy selector: intraday, swing, position/long-term.
- CSV OHLCV upload and basic data-quality checks.
- EMA/RSI/ATR strategy example with BUY / WAIT / downside-watch output.
- ATR-based stop/target illustration and risk-based quantity estimate.
- Paper portfolio and explicit confirmation before each simulated order.
- Daily-loss and open-position limits.
- Audit journal stored locally.
- Broker/news/global-market/ML integration plan and safe adapter placeholders.

## Not connected yet
- Groww authentication or live order API.
- Live NSE/BSE feed or global exchange feeds.
- Real-time political/news sentiment feed.
- Validated ML predictions or self-modifying strategies.
- 24/7 cloud hosting, push notifications or live order execution.

These require account-specific access, paid/authorized data sources, deployment, testing, and in some cases broker/exchange compliance. No API key or password should be shared in chat.

## Run on PC (Windows)
1. Install Python 3.10 or newer.
2. Extract this ZIP.
3. Open Command Prompt in the extracted folder.
4. Run:
   `py -m venv .venv`
   `.venv\\Scripts\\activate`
   `pip install -r requirements.txt`
   `streamlit run app/dashboard.py`
5. Open the local URL shown in the terminal.

## Run on Mac/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app/dashboard.py
```

## Android access
For same-Wi-Fi testing only, start Streamlit with:
`streamlit run app/dashboard.py --server.address 0.0.0.0`
Then open `http://PC-LAN-IP:8501` on Android. Do not expose this port to the public internet. For remote/24-hour access, deploy behind HTTPS authentication on a secured server. That deployment is not included.

## Data format
Upload a CSV with columns:
`timestamp,open,high,low,close,volume`
One symbol per CSV, sorted oldest to newest. Use properly licensed data. Intraday mode needs intraday candles; swing/position can use daily candles.

## Risk defaults (editable in sidebar)
- Risk per trade: 0.5% of paper equity
- Daily loss lock: 1.5%
- Max open positions: 3
- Reward/risk illustration: 2:1
These are example controls, not a guarantee or a personalized recommendation. Brokerage, taxes, spread, slippage and gaps can cause actual losses beyond a planned stop.

## Groww integration gate
Official docs: https://groww.in/trade-api/docs/python-sdk
The published API describes live quotes/feeds and order APIs for supported segments. Verify current subscription, account eligibility, static-IP/network requirements, broker controls and retail-algo compliance directly with Groww before connecting. Keep the live adapter disabled until those checks are completed.

## ML and news gate
A future model should be trained and evaluated with time-ordered walk-forward tests, no look-ahead leakage, realistic fees/slippage, and a paper forward-test. News sources need licensing, timestamps, source attribution, deduplication and stale-feed detection. The model must not rewrite or deploy itself into live trading without human review.

## Safety
- This version has no live order-placement code.
- Never paste broker API keys, OTPs, passwords or TOTP secrets into ChatGPT or source files.
- Use paper mode until a strategy has been independently validated.
- This software does not promise accurate predictions or profits.
