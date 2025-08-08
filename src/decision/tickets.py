
from dataclasses import dataclass

@dataclass
class Ticket:
    symbol: str
    side: str
    entry: float
    size: float
    tp: float
    sl: float
    thesis: list
    expiry: str
    risk_level: str
    triggers: list

def make_ticket(symbol, last_close, atr, weights, risk_cfg, signals):
    # toy logic
    entry = last_close * 1.01
    sl = last_close - risk_cfg["atr_k_sl"]*atr
    tp = last_close + risk_cfg["atr_k_tp"]*atr
    return Ticket(
        symbol=symbol, side="LONG", entry=entry, size=0.5,
        tp=tp, sl=sl, thesis=signals, expiry="T+1 15:00 +07:00",
        risk_level="AMBER", triggers=["BOCPD_phase_shift"]
    )
