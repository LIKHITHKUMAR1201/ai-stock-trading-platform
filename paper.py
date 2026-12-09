import json
from pathlib import Path
from datetime import datetime, timezone
STATE=Path("paper_state.json")

def load_state(starting):
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {"starting_equity":float(starting),"cash":float(starting),
            "positions":[],"trades":[],"daily_realized_loss":0.0}

def save_state(state):
    STATE.write_text(json.dumps(state,indent=2))

def approve_paper_order(state,symbol,qty,entry,stop,target):
    cost=qty*entry
    if qty<=0 or cost>state["cash"]:
        raise ValueError("Insufficient paper cash.")
    state["cash"]-=cost
    stamp=datetime.now(timezone.utc).isoformat()
    state["positions"].append({"symbol":symbol,"qty":qty,"entry":entry,
        "stop_loss":stop,"take_profit":target,"opened_at":stamp})
    state["trades"].append({"time":stamp,"side":"PAPER_BUY","symbol":symbol,
        "qty":qty,"price":entry,"status":"SIMULATED"})

def reset_state(starting):
    if STATE.exists(): STATE.unlink()
    return load_state(starting)
