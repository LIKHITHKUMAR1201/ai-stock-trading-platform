import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pandas as pd
import streamlit as st
from engine.strategy import analyze
from engine.paper import load_state, save_state, approve_paper_order, reset_state
from engine.risk import size_position

st.set_page_config(page_title="AI Stock Trading Platform", page_icon="📈", layout="wide")
st.title("📈 AI Stock Trading Platform")
st.caption("India-first · Groww planned · Paper trading only · Human approval required")

cfg = json.loads(Path("config.json").read_text())
if cfg.get("live_trading_enabled") is not False:
    st.error("Safety lock: this version must remain paper-only.")
    st.stop()

state = load_state(cfg["starting_paper_equity"])
with st.sidebar:
    st.header("Trading controls")
    style = st.selectbox("Strategy", ["Intraday", "Swing", "Position / long-term"])
    symbol = st.text_input("NSE/BSE symbol", "RELIANCE").strip().upper()
    risk_pct = st.number_input("Risk per trade (%)", 0.1, 1.0, float(cfg["risk_per_trade_pct"]), 0.1)
    daily_limit = st.number_input("Daily loss limit (%)", 0.5, 5.0, float(cfg["daily_loss_limit_pct"]), 0.5)
    max_positions = st.number_input("Maximum open positions", 1, 10, int(cfg["max_open_positions"]))
    st.divider()
    st.info("Broker: Groww (not connected). Live orders are disabled.")
    if st.button("Reset paper account"):
        reset_state(cfg["starting_paper_equity"])
        st.rerun()

m1,m2,m3 = st.columns(3)
m1.metric("Paper cash", f"₹ / account units {state['cash']:,.2f}")
m2.metric("Open paper positions", len(state["positions"]))
m3.metric("Execution mode", "PAPER ONLY")

upload = st.file_uploader("Upload licensed OHLCV CSV for one stock", type=["csv"])
if upload is None:
    st.warning("Upload a CSV containing timestamp, open, high, low, close, volume. No live prices are being fetched.")
    st.subheader("Platform roadmap")
    st.write("Groww API · real-time NSE/BSE feed · global market adapters · licensed news intelligence · walk-forward ML validation · secured Android/PC access.")
    st.stop()

try:
    df = pd.read_csv(upload)
    signal = analyze(df, style.lower().split(" ")[0])
except Exception as e:
    st.error(f"Data or analysis error: {e}")
    st.stop()

left,right = st.columns([1.3,1])
with left:
    st.subheader(f"{symbol} · {style}")
    chart = df.copy()
    if "timestamp" in chart and "close" in chart:
        chart["timestamp"] = pd.to_datetime(chart["timestamp"], errors="coerce")
        st.line_chart(chart.set_index("timestamp")["close"])
    st.json(signal)
with right:
    st.subheader("Proposed risk plan")
    if signal["action"] == "BUY":
        qty = size_position(state["cash"], signal["entry"], signal["stop_loss"], risk_pct)
        risk_cash = qty * (signal["entry"] - signal["stop_loss"])
        st.metric("Estimated quantity", qty)
        st.metric("Planned loss at stop (before gaps/costs)", f"{risk_cash:,.2f}")
        st.metric("Illustrative target", f"{signal['take_profit']:,.2f}")
        day_loss = state.get("daily_realized_loss", 0.0)
        if day_loss >= state["starting_equity"] * daily_limit / 100:
            st.error("Daily loss lock active. New paper trades blocked.")
        elif len(state["positions"]) >= max_positions:
            st.error("Maximum open positions reached.")
        elif qty < 1:
            st.error("Position size is zero under the configured risk and cash limits.")
        else:
            st.warning("Review the symbol, price, quantity, stop and target. This is a simulation only.")
            confirm = st.checkbox("I approve this PAPER order")
            if st.button("Place simulated paper order", disabled=not confirm):
                approve_paper_order(state, symbol, qty, signal["entry"], signal["stop_loss"], signal["take_profit"])
                save_state(state)
                st.success("Paper order recorded. No broker order was sent.")
                st.rerun()
    else:
        st.info("No buy order proposed. Waiting is a valid decision.")

st.subheader("Paper positions")
if state["positions"]:
    st.dataframe(pd.DataFrame(state["positions"]), use_container_width=True)
else:
    st.caption("No open paper positions.")
st.subheader("Paper trade journal")
if state["trades"]:
    st.dataframe(pd.DataFrame(state["trades"]), use_container_width=True)
else:
    st.caption("No paper trades recorded.")

st.divider()
st.caption("Educational prototype. Signals are not financial advice, not validated predictions, and not connected to Groww or any live market feed.")
