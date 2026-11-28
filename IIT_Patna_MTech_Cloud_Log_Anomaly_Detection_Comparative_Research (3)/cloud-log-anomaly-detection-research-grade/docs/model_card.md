# Model card

## Model identity
- Model: scikit-learn Isolation Forest
- Task: unsupervised/novelty-style anomaly detection on tabular numerical telemetry
- Intended status: academic proof-of-concept only

## Intended use
Demonstrate a reproducible training and evaluation workflow on synthetic telemetry and illustrate repeated inference in a local simulator.

## Out-of-scope use
Production security monitoring, incident decisions, automated blocking, service-level alerting, compliance decisions, or claims about live cloud infrastructure.

## Inputs
Seven numerical features: CPU, memory, disk, error rate, request rate, failed logins, response time. See `data_dictionary.md`.

## Training data
6,000 generated normal records and 600 generated anomaly records. The model is fitted only on 4,500 normal training records. Synthetic labels are used only for held-out evaluation.

## Performance
Recorded held-out synthetic metrics: accuracy 0.9367, precision 0.8186, recall 1.0000, F1 0.9002. Confusion matrix: TN=1,367, FP=133, FN=0, TP=600. These metrics are specific to the generated dataset and one experiment.

## Known limitations
Synthetic distribution gap, single split, no temporal modelling, no host identity, no real logs, no live cloud ingestion, no calibrated probability, and no external validation. The monitoring generator differs from training distributions and may produce false positives.

## Human oversight
Treat predictions as investigation candidates. Do not trigger automated remediation or security enforcement based on this model.

## Maintenance
Re-evaluate using representative, consented, governed operational data before any real-world deployment. Monitor drift and false-positive burden; version datasets, code, dependencies, and model artifacts.
