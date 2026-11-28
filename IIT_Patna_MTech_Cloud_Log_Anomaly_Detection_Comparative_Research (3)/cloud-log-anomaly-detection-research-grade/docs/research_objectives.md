# Research objectives

## Primary objective
Implement and evaluate an Isolation Forest anomaly detector trained on normal-only synthetic cloud/application telemetry.

## Specific objectives
1. Define a seven-feature telemetry schema with units and operational interpretation.
2. Generate a reproducible labelled dataset with explicit normal and simulated anomaly populations.
3. Separate normal observations into training and held-out subsets; exclude anomaly examples from fitting.
4. Fit Isolation Forest with documented hyperparameters.
5. Convert estimator output (-1, +1) into anomaly labels (1, 0) consistently.
6. Evaluate the held-out set using accuracy, precision, recall, F1-score, confusion matrix, and a classification report.
7. Persist the estimator and machine-readable experiment outputs.
8. Demonstrate repeated inference using a synthetic event stream.
9. Identify false-positive, distribution-shift, synthetic-data, and deployment limitations.

## Objective-to-evidence mapping

| Objective | Evidence |
|---|---|
| Feature schema | `data_dictionary.md`, source `FEATURES` list |
| Reproducible data | `data/processed/cloud_activity_dataset.csv` |
| Normal-only fitting | `src/anomaly_detection.py` training selection |
| Model configuration | estimator constructor in source and `config/experiment.json` |
| Evaluation | `results/evaluation_metrics.json`, prediction CSV, classification report |
| Diagnostics | `results/graphs/` |
| Repeated inference | `src/realtime_monitor.py`, application log and alert CSV |
| Limitations | `statistical_validity.md`, `limitations.md`, `model_card.md` |
