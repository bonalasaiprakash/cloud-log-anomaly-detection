# Project overview

## Project particulars

- **Title:** Machine Learning-Based Cloud Log Anomaly Detection
- **Programme:** M.Tech, Data Science and Engineering
- **Specialization:** Artificial Intelligence and Data Science Engineering
- **Institute:** Indian Institute of Technology Patna
- **Student:** BONALA SAI PRAKASH
- **Roll number:** 25S08RES97
- **Supervisor:** RAJIV MISHRA, Associate Professor and HOD, Department of Computer Science and Engineering
- **Academic year:** 2025–2026

## Motivation
Cloud-hosted applications produce operational signals such as resource utilization, request volume, error frequency, authentication failures and response latency. Unusual combinations of these signals can be associated with service degradation, overload or suspicious activity. A machine-learning anomaly detector can provide a way to flag observations that differ from a learned baseline.

## Project approach
This project implements a controlled proof-of-concept. It synthesizes numerical telemetry records, fits an Isolation Forest estimator on normal training observations, evaluates it against a held-out set containing normal and simulated anomalous records, and demonstrates repeated inference on a separately generated event stream.

## Implemented scope
1. Generate 6,000 normal and 600 simulated anomaly records.
2. Represent each observation with seven numerical features.
3. Split normal records into training and test partitions.
4. Fit Isolation Forest using only normal training records.
5. Evaluate binary predictions and save model/results/plots.
6. Run a 60-event inference simulation and write local log/CSV outputs.

## Scope boundary
The code does not ingest actual cloud logs, connect to AWS CloudWatch, parse free-form text, perform root-cause analysis, send external notifications or remediate infrastructure. These are potential extensions, not implemented capabilities.
