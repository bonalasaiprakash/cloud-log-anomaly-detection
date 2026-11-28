# Implementation details

## Training module
`src/anomaly_detection.py` defines the feature list, deterministic synthetic data generator, train/test preparation, Isolation Forest estimator, metric computation, and artifact generation.

## Monitoring module
`src/realtime_monitor.py` loads the serialized model, generates synthetic events, runs one-row inference, and appends local records. The event generator is independent from the offline training generator; its distribution is not guaranteed to match the training distribution.

## Artifact formats
- CSV: dataset and row-level predictions.
- JSON: aggregate evaluation metrics.
- TXT: classification report.
- PNG: confusion matrix and feature-distribution plot.
- Joblib: serialized scikit-learn estimator.
- JSON Lines: monitoring event records.

## Directory behaviour
The training script creates required output directories. It overwrites the dataset, model, metrics, prediction table, report, and plots on a new run. The monitoring script appends to its log and alert CSV. Preserve or archive prior outputs before rerunning if historical comparisons are required.

## Model serialization
Only load a joblib model from a trusted source. Serialized Python objects can execute code during loading. Keep model and dependency versions aligned; do not load arbitrary model files downloaded from unknown sources.
