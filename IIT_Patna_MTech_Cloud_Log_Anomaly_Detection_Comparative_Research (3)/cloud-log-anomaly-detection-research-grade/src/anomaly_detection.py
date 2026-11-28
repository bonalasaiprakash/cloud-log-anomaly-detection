import os
import json
import time
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import joblib

from sklearn.ensemble import IsolationForest
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)
from sklearn.model_selection import train_test_split

# Reproducibility
RANDOM_STATE = 42

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data", "processed")
MODEL_DIR = os.path.join(BASE_DIR, "models")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
GRAPHS_DIR = os.path.join(RESULTS_DIR, "graphs")
REPORTS_DIR = os.path.join(RESULTS_DIR, "reports")

for directory in [DATA_DIR, MODEL_DIR, RESULTS_DIR, GRAPHS_DIR, REPORTS_DIR]:
    os.makedirs(directory, exist_ok=True)

FEATURES = [
    "cpu_usage",
    "memory_usage",
    "disk_usage",
    "error_rate",
    "request_rate",
    "failed_logins",
    "response_time_ms"
]

def generate_dataset(normal_count=6000, anomaly_count=600):
    """Generate simulated telemetry with a fresh, deterministic RNG per call."""
    rng = np.random.default_rng(RANDOM_STATE)

    normal = pd.DataFrame({
        "cpu_usage": rng.normal(35, 12, normal_count).clip(1, 75),
        "memory_usage": rng.normal(48, 10, normal_count).clip(10, 80),
        "disk_usage": rng.normal(55, 12, normal_count).clip(10, 85),
        "error_rate": rng.exponential(0.8, normal_count).clip(0, 5),
        "request_rate": rng.normal(120, 25, normal_count).clip(30, 220),
        "failed_logins": rng.poisson(0.3, normal_count),
        "response_time_ms": rng.normal(180, 45, normal_count).clip(40, 400)
    })

    anomaly = pd.DataFrame({
        "cpu_usage": rng.normal(92, 5, anomaly_count).clip(70, 100),
        "memory_usage": rng.normal(94, 4, anomaly_count).clip(75, 100),
        "disk_usage": rng.normal(93, 5, anomaly_count).clip(75, 100),
        "error_rate": rng.normal(18, 5, anomaly_count).clip(6, 40),
        "request_rate": rng.normal(420, 90, anomaly_count).clip(220, 800),
        "failed_logins": rng.poisson(12, anomaly_count),
        "response_time_ms": rng.normal(1500, 400, anomaly_count).clip(500, 4000)
    })

    normal["actual_label"] = 0
    anomaly["actual_label"] = 1

    dataset = pd.concat([normal, anomaly], ignore_index=True)
    dataset = dataset.sample(frac=1, random_state=RANDOM_STATE).reset_index(drop=True)
    return dataset

def main():
    print("\n=== CLOUD LOG ANOMALY DETECTION ===")

    dataset = generate_dataset()
    dataset.to_csv(os.path.join(DATA_DIR, "cloud_activity_dataset.csv"), index=False)

    # Keep the known labels for evaluation only.
    normal_data = dataset[dataset["actual_label"] == 0]
    anomaly_data = dataset[dataset["actual_label"] == 1]

    normal_train, normal_test = train_test_split(
        normal_data,
        test_size=0.25,
        random_state=RANDOM_STATE
    )

    test_data = pd.concat([normal_test, anomaly_data], ignore_index=True)
    test_data = test_data.sample(frac=1, random_state=RANDOM_STATE).reset_index(drop=True)

    X_train = normal_train[FEATURES]
    X_test = test_data[FEATURES]
    y_test = test_data["actual_label"]

    print(f"Training normal observations: {len(X_train)}")
    print(f"Testing observations: {len(X_test)}")

    model = IsolationForest(
        n_estimators=200,
        contamination=0.08,
        random_state=RANDOM_STATE,
        n_jobs=-1
    )

    start_time = time.perf_counter()
    model.fit(X_train)
    predictions = model.predict(X_test)
    elapsed = time.perf_counter() - start_time

    # Isolation Forest: -1 means anomaly; +1 means normal.
    predicted_labels = (predictions == -1).astype(int)

    test_data["predicted_label"] = predicted_labels
    test_data["detection_result"] = np.where(
        predicted_labels == 1, "ANOMALY", "NORMAL"
    )
    test_data.to_csv(
        os.path.join(RESULTS_DIR, "detection_results.csv"),
        index=False
    )

    metrics = {
        "accuracy": round(float(accuracy_score(y_test, predicted_labels)), 4),
        "precision": round(float(precision_score(y_test, predicted_labels, zero_division=0)), 4),
        "recall": round(float(recall_score(y_test, predicted_labels, zero_division=0)), 4),
        "f1_score": round(float(f1_score(y_test, predicted_labels, zero_division=0)), 4),
        "training_samples": int(len(X_train)),
        "testing_samples": int(len(X_test)),
        "actual_anomalies": int(y_test.sum()),
        "detected_anomalies": int(predicted_labels.sum()),
        "fit_and_prediction_time_seconds": round(elapsed, 4)
    }

    with open(os.path.join(RESULTS_DIR, "evaluation_metrics.json"), "w") as file:
        json.dump(metrics, file, indent=4)

    joblib.dump(model, os.path.join(MODEL_DIR, "isolation_forest_model.joblib"))

    print("\n=== EVALUATION METRICS ===")
    for key, value in metrics.items():
        print(f"{key}: {value}")

    print("\n=== CLASSIFICATION REPORT ===")
    report = classification_report(
        y_test, predicted_labels,
        target_names=["Normal", "Anomaly"],
        zero_division=0
    )
    print(report)
    with open(os.path.join(REPORTS_DIR, "classification_report.txt"), "w", encoding="utf-8") as report_file:
        report_file.write(report)

    # Confusion matrix
    cm = confusion_matrix(y_test, predicted_labels)
    plt.figure(figsize=(6, 5))
    plt.imshow(cm, cmap="Blues")
    plt.title("Isolation Forest - Confusion Matrix")
    plt.xlabel("Predicted label")
    plt.ylabel("Actual label")
    plt.xticks([0, 1], ["Normal", "Anomaly"])
    plt.yticks([0, 1], ["Normal", "Anomaly"])
    for i in range(2):
        for j in range(2):
            plt.text(j, i, str(cm[i, j]), ha="center", va="center")
    plt.tight_layout()
    plt.savefig(os.path.join(GRAPHS_DIR, "confusion_matrix.png"), dpi=150)
    plt.close()

    # Feature distribution comparison
    plt.figure(figsize=(10, 6))
    for feature in ["cpu_usage", "memory_usage", "error_rate", "response_time_ms"]:
        plt.hist(
            normal_data[feature],
            bins=40,
            alpha=0.45,
            density=True,
            label=f"{feature} - normal"
        )
        plt.hist(
            anomaly_data[feature],
            bins=40,
            alpha=0.45,
            density=True,
            label=f"{feature} - simulated anomaly"
        )
    plt.title("Normal and Simulated Anomalous Activity Distributions")
    plt.xlabel("Feature value")
    plt.ylabel("Density")
    plt.legend(fontsize=7)
    plt.tight_layout()
    plt.savefig(os.path.join(GRAPHS_DIR, "activity_distributions.png"), dpi=150)
    plt.close()

    print("\nSaved files:")
    print("Dataset: data/processed/cloud_activity_dataset.csv")
    print("Model: models/isolation_forest_model.joblib")
    print("Predictions: results/detection_results.csv")
    print("Metrics: results/evaluation_metrics.json")
    print("Classification report: results/reports/classification_report.txt")
    print("Graphs: results/graphs/confusion_matrix.png")
    print("        results/graphs/activity_distributions.png")
    print("\nExperiment completed successfully.")

if __name__ == "__main__":
    main()
