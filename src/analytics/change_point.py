
import numpy as np

def cusum(series, k=0.5):
    pos, neg = 0.0, 0.0
    alerts = []
    for i, x in enumerate(series):
        pos = max(0, pos + x - k)
        neg = min(0, neg + x + k)
        if pos > k: alerts.append((i, "up"))
        if neg < -k: alerts.append((i, "down"))
    return alerts
