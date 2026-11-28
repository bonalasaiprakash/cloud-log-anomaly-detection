# Comparative anomaly-detection experiments

## Purpose
Compare Isolation Forest, Local Outlier Factor (LOF), and One-Class SVM on the same generated telemetry using a normal-only training protocol.

## Protocol
- Five split seeds: 11, 22, 33, 42, and 55.
- Dataset generation remains deterministic (seed 42).
- Training uses only normal observations; testing combines held-out normal observations and simulated anomalies.
- LOF uses `novelty=True`; LOF and One-Class SVM use standardized features.
- Native estimator decision boundaries produce binary metrics. Anomaly scores reverse `decision_function`, so larger means more anomalous.
- Average precision (AP) summarizes the precision-recall curve; it is not ROC-AUC.

## Run
```bash
python src/comparative_experiments.py
```

## Outputs
- `results/comparative/per_seed_metrics.csv`
- `results/comparative/mean_std_summary.csv`
- `results/comparative/experiment_metadata.json`
- `results/comparative/graphs/precision_recall_seed42.png`
- `results/comparative/isolation_forest_threshold_sensitivity.csv`
- `results/comparative/graphs/threshold_sensitivity_seed42.png`

## Interpretation
This is a synthetic benchmark. Simulated anomalies may be easier to separate than real cloud events. Report per-seed values and mean ± standard deviation; do not claim production performance. The PR curve and threshold sweep use seed 42 as a representative split. Threshold selection should use validation data and operational costs, not the final test set. The threshold sweep is diagnostic, not a calibrated operating point.
