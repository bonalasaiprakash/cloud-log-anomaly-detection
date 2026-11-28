# Future enhancements

## Priority 1 — strengthen experimental validity
- Add repeated-seed experiments and confidence intervals.
- Compare Isolation Forest with Local Outlier Factor, One-Class SVM, and robust statistical baselines.
- Add precision-recall curves, PR-AUC, ROC-AUC, and threshold-sensitivity analysis.
- Use public, documented log/telemetry datasets with a clear licence and train/test protocol.
- Add temporal or host-based splits to reduce leakage and over-optimistic evaluation.

## Priority 2 — improve telemetry realism
- Include host/service identity, timestamps, rolling-window features, and workload context.
- Model seasonal and workload-dependent baselines.
- Evaluate concept drift and contamination robustness.
- Calibrate alert thresholds to operational cost and acceptable false-alarm rates.

## Priority 3 — engineering maturity
- Introduce typed configuration and structured logging.
- Add schema validation and input quality checks.
- Package the code as an installable Python module.
- Add CI for linting, type checks, tests, and reproducibility.
- Version datasets and model artifacts.

## Priority 4 — cloud integration (not currently implemented)
- Build a separate CloudWatch ingestion adapter with least-privilege IAM.
- Buffer and validate telemetry before inference.
- Add durable alert delivery and deduplication.
- Add dashboards, health checks, drift monitoring, and audit trails.
- Require human approval and safety controls before any remediation.
