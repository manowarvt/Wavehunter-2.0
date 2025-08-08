
import pandas as pd
import numpy as np

def compute_fast_features(df: pd.DataFrame) -> pd.DataFrame:
    # expects columns: symbol, ts, o,h,l,c,v
    out = df.copy()
    out["r1m"] = out.groupby("symbol")["c"].pct_change(1)
    out["r5m"] = out.groupby("symbol")["c"].pct_change(5)
    # simple RSI placeholder
    delta = out.groupby("symbol")["c"].diff().fillna(0.0)
    up = np.where(delta>0, delta, 0.0)
    down = np.where(delta<0, -delta, 0.0)
    roll = 14
    rs = pd.Series(up).rolling(roll).mean() / (pd.Series(down).rolling(roll).mean()+1e-9)
    out["rsi"] = 100 - (100/(1+rs))
    # volume z-score placeholder
    out["v_z"] = (out["v"] - out["v"].rolling(50).mean())/(out["v"].rolling(50).std()+1e-9)
    return out
