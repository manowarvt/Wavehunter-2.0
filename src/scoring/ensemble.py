
import numpy as np

def medi_score(tech, flow, sentiment, anomaly, weights):
    t, f, s, a = tech, flow, sentiment, (1 - anomaly)  # lower anomaly -> higher score
    w = weights
    score = w["tech"]*t + w["flow"]*f + w["sentiment"]*s + w["anomaly"]*a
    return float(score)
