# Validation record for packaged revision

Validation was performed in the package-building environment on 2026-11-29.

## Automated tests
Command: `python -m pytest -q`

Outcome: **6 passed**.

## Training/evaluation execution
Command: `python src/anomaly_detection.py`

Outcome: completed successfully. The generated run reported:
- Accuracy: 0.9367
- Precision: 0.8186
- Recall: 1.0000
- F1-score: 0.9002
- Training rows: 4,500
- Test rows: 2,100
- Actual simulated anomalies: 600
- Predicted anomalies: 733
- Fit and prediction time: 0.3083 seconds in this environment

The classification confusion matrix is TN=1,367, FP=133, FN=0, TP=600.

## Monitoring output-schema check
The monitoring simulation was executed with its one-second delay suppressed for validation. All 60 events completed and the alert CSV was written with columns for timestamp, seven features, injected test-event indicator, and prediction. This validates the local simulator path and CSV schema; it does not establish real-time throughput or operational detection quality.

## Boundaries
These checks validate code execution and lightweight tests. They do not constitute independent scientific replication, production validation, security certification, or supervisor approval.
