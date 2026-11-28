# Research proposal

## Title
Machine Learning Based Cloud Log Anomaly Detection

## Background
Cloud-hosted applications emit operational signals such as CPU utilization, memory utilization, disk utilization, request volume, error rates, authentication failures, and response latency. A deviation from normal operating behaviour can be an early indication of resource saturation, service degradation, misuse, or an application fault. Static thresholds are easy to implement but may require manual tuning and may not capture combinations of moderately unusual signals.

Unsupervised anomaly detection offers a way to model typical observations without requiring a complete catalogue of failure signatures. Isolation Forest is selected as a practical tree-ensemble baseline because it isolates observations through random feature and split selection.

## Research problem
The project investigates whether a model fitted only on simulated normal numerical telemetry can flag a separate set of simulated anomalous observations. It is a controlled proof-of-concept, not an evaluation on production cloud logs.

## Research question
How effectively does an Isolation Forest model trained on normal-only synthetic telemetry distinguish labelled synthetic anomalies from held-out normal observations under a fixed experiment?

## Proposed contribution
- A reproducible synthetic telemetry generator with explicit normal/anomaly labels.
- A normal-only training protocol to demonstrate unsupervised fitting.
- A held-out evaluation pipeline with standard binary classification metrics.
- Saved row-level predictions, metrics, plots, and a repeat-inference simulation.
- A documented analysis of false positives, validity threats, and the gap to real cloud deployment.

## Delimitation
The work does not claim raw log parsing, live AWS CloudWatch ingestion, multi-host correlation, root-cause diagnosis, external alert delivery, automated remediation, or production readiness.
