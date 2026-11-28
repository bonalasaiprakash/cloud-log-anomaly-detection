import os
import time
import csv
import json
import joblib
import numpy as np
import pandas as pd
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE, "models", "isolation_forest_model.joblib")
LOG_PATH = os.path.join(BASE, "results", "application.log")
ALERT_PATH = os.path.join(BASE, "results", "anomaly_alerts.csv")

FEATURES = [
    "cpu_usage", "memory_usage", "disk_usage",
    "error_rate", "request_rate", "failed_logins",
    "response_time_ms"
]

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Train the model first using src/anomaly_detection.py")

model = joblib.load(MODEL_PATH)
rng = np.random.default_rng()

def generate_event(anomaly=False):
    if anomaly:
        values = [
            rng.uniform(85, 100),
            rng.uniform(85, 100),
            rng.uniform(80, 100),
            rng.uniform(10, 30),
            rng.uniform(300, 700),
            int(rng.integers(8, 25)),
            rng.uniform(900, 3000)
        ]
    else:
        values = [
            rng.uniform(15, 65),
            rng.uniform(25, 70),
            rng.uniform(25, 75),
            rng.uniform(0, 3),
            rng.uniform(60, 180),
            int(rng.integers(0, 2)),
            rng.uniform(80, 300)
        ]

    return dict(zip(FEATURES, values))

def main():
    print("Starting cloud activity monitoring...")
    print("Press Ctrl+C to stop.\n")

    new_file = not os.path.exists(ALERT_PATH)

    with open(ALERT_PATH, "a", newline="") as alert_file:
        writer = csv.DictWriter(
            alert_file,
            fieldnames=["timestamp", *FEATURES, "injected_test_event", "prediction"]
        )
        if new_file:
            writer.writeheader()

        try:
            for count in range(1, 61):
                # Inject a controlled abnormal event every 10 records.
                injected = count % 10 == 0
                event = generate_event(anomaly=injected)

                timestamp = datetime.now(timezone.utc).isoformat()
                row = pd.DataFrame([event], columns=FEATURES)

                prediction = int(model.predict(row)[0])
                result = "ANOMALY" if prediction == -1 else "NORMAL"

                record = {
                    "timestamp": timestamp,
                    **event,
                    "injected_test_event": injected,
                    "prediction": result
                }

                with open(LOG_PATH, "a") as log_file:
                    log_file.write(json.dumps(record) + "\n")

                writer.writerow({
                    "timestamp": timestamp,
                    **event,
                    "prediction": result
                })
                alert_file.flush()

                print(
                    f"[{count:02d}/60] {timestamp} | "
                    f"CPU={event['cpu_usage']:.1f}% | "
                    f"Memory={event['memory_usage']:.1f}% | "
                    f"Result={result}"
                )

                if result == "ANOMALY":
                    print("  !!! ANOMALY ALERT: Unusual activity detected !!!")

                time.sleep(1)

        except KeyboardInterrupt:
            print("\nMonitoring stopped by user.")

    print("\nMonitoring demonstration completed.")
    print("Log file:", LOG_PATH)
    print("Alert file:", ALERT_PATH)

if __name__ == "__main__":
    main()
