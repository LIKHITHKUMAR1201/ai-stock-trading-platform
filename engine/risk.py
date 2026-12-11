def size_position(cash, entry, stop, risk_pct):
    if cash<=0 or entry<=0 or stop is None or stop<=0 or stop>=entry:
        return 0
    max_risk=cash*risk_pct/100.0
    by_risk=int(max_risk/(entry-stop))
    by_cash=int(cash/entry)
    return max(0,min(by_risk,by_cash))
