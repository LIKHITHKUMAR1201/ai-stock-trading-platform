import pandas as pd
import numpy as np

def analyze(df, style="swing"):
    needed = {"timestamp","open","high","low","close","volume"}
    if not needed.issubset(df.columns):
        raise ValueError("CSV needs timestamp, open, high, low, close, volume columns.")
    x = df.copy()
    for c in ["open","high","low","close","volume"]:
        x[c] = pd.to_numeric(x[c], errors="coerce")
    x = x.dropna(subset=["open","high","low","close","volume"])
    if len(x) < 30:
        raise ValueError("At least 30 valid candles are required.")
    x["ema9"] = x.close.ewm(span=9, adjust=False).mean()
    x["ema21"] = x.close.ewm(span=21, adjust=False).mean()
    d = x.close.diff()
    gain = d.clip(lower=0).ewm(alpha=1/14, adjust=False).mean()
    loss = (-d.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
    x["rsi"] = 100 - 100/(1 + gain/loss.replace(0,np.nan))
    pc = x.close.shift()
    tr = pd.concat([x.high-x.low,(x.high-pc).abs(),(x.low-pc).abs()],axis=1).max(axis=1)
    x["atr"] = tr.rolling(14).mean()
    r=x.iloc[-1]
    if pd.isna(r.rsi) or pd.isna(r.atr) or r.atr<=0:
        return {"action":"WAIT","reason":"Indicators unavailable"}
    up = r.ema9 > r.ema21 and 50 <= r.rsi <= 68
    down = r.ema9 < r.ema21 and 32 <= r.rsi <= 50
    if up:
        mult={"intraday":1.2,"swing":1.8,"position":2.5}.get(style,1.8)
        entry=float(r.close); stop=entry-mult*float(r.atr)
        target=entry+2*(entry-stop); action="BUY"
    else:
        entry=float(r.close); stop=target=None
        action="WATCH_DOWNSIDE" if down else "WAIT"
    return {"action":action,"entry":entry,"stop_loss":stop,"take_profit":target,
            "rsi":round(float(r.rsi),2),"atr":round(float(r.atr),4),
            "ema9":round(float(r.ema9),4),"ema21":round(float(r.ema21),4),
            "last_candle":str(r.timestamp),
            "model_note":"Rule-based example only; not ML and not a calibrated probability."}
