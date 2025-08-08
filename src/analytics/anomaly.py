
from sklearn.ensemble import IsolationForest
import numpy as np

class AnomalyModel:
    def __init__(self):
        self.model = IsolationForest(n_estimators=200, contamination=0.02, random_state=42)

    def fit(self, X):
        self.model.fit(X)

    def score(self, X):
        raw = -self.model.score_samples(X)
        # normalize 0..1
        s = (raw - raw.min())/(raw.max()-raw.min()+1e-9)
        return s
