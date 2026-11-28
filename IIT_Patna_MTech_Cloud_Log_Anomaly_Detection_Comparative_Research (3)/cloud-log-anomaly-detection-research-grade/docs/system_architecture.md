# System architecture

## Logical architecture

```text
Synthetic telemetry generator
          |
          v
Labelled feature table (7 features + evaluation label)
          |
          +-------------------------------+
          |                               |
          v                               v
Normal-only training subset       Held-out test set
          |                       (normal + anomaly)
          v                               |
Isolation Forest fit                     |
          |                               |
          +----------> Prediction <-------+
                         |
                         v
             Metrics + row-level results
                         |
             +-----------+-----------+
             |           |           |
             v           v           v
          Model      JSON/CSV     Diagnostic
          artifact   reports      figures

Separate monitoring demonstration:
synthetic event generator -> saved model -> prediction -> console alert
                                                     -> JSONL log + CSV
```

## Components
- **Generator:** creates the synthetic normal and anomaly populations and shuffles the records.
- **Partitioner:** splits only normal observations into training and held-out normal samples; anomaly examples are appended to the test set.
- **Estimator:** fits scikit-learn Isolation Forest on seven feature columns.
- **Evaluator:** maps `-1` to anomaly and `+1` to normal and computes metrics.
- **Artifact writer:** saves model, dataset, predictions, metrics, report, and plots.
- **Event simulator:** generates one synthetic event at a time, loads the saved model, predicts, and appends local records.

## Data contracts
The training and inference paths must use the same feature names and order. `actual_label` is a ground-truth field for evaluation only and must never be passed to the estimator. `predicted_label` and `detection_result` are output fields, not model inputs.

## Deployment boundary
The current architecture is a local/offline Python workflow. EC2 was used as an execution environment in the recorded project work, but the code does not create a managed cloud service or connect to CloudWatch. A future cloud architecture would require authenticated ingestion, schema validation, buffering, monitoring, alert management, access controls, and operational ownership.
