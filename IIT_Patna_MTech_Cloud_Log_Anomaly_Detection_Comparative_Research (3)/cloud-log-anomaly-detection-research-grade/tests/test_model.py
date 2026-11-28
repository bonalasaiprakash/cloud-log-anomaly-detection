import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest


FEATURES = [
    "cpu_usage", "memory_usage", "disk_usage",
    "error_rate", "request_rate", "failed_logins",
    "response_time_ms"
]


def test_isolation_forest_returns_expected_labels():
    rng = np.random.default_rng(7)
    frame = pd.DataFrame(
        rng.normal(size=(100, len(FEATURES))),
        columns=FEATURES
    )
    model = IsolationForest(
        n_estimators=20,
        contamination=0.1,
        random_state=7
    )
    model.fit(frame)
    predictions = model.predict(frame)
    assert set(np.unique(predictions)).issubset({-1, 1})
    mapped = (predictions == -1).astype(int)
    assert set(np.unique(mapped)).issubset({0, 1})
