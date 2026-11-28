# Machine Learning-Based Cloud Log Anomaly Detection

**M.Tech Project-II · Data Science and Engineering · Indian Institute of Technology Patna**

**Student:** BONALA SAI PRAKASH · **Roll No.:** 25S08RES97  
**Supervisor:** RAJIV MISHRA, Associate Professor and Head, Department of Computer Science and Engineering  
**Academic year:** 2025–2026

---

## Research scope

This repository is a reproducible research prototype that investigates whether an **Isolation Forest** model trained on normal observations can identify unusual patterns in simulated cloud/application telemetry.

> **Scope boundary:** The current implementation uses generated numerical telemetry. It does not ingest live AWS CloudWatch data, parse raw free-form application logs, deploy an agent on cloud infrastructure, perform root-cause analysis, route alerts to an external service, or remediate infrastructure. Report all results as synthetic-data proof-of-concept results—not production-cloud performance.

## Research question

To what extent can an unsupervised Isolation Forest model, fitted only on normal training observations, distinguish simulated anomalous activity from simulated normal cloud/application telemetry under a fixed and reproducible experimental protocol?

## Implemented pipeline

1. Generate a labelled synthetic dataset using a fixed random seed.
2. Separate normal observations from simulated anomaly observations.
3. Split normal observations into training and held-out normal test subsets.
4. Fit Isolation Forest on normal training data only.
5. Evaluate on held-out normal observations combined with simulated anomalies.
6. Save model, row-level predictions, metrics, classification report, and diagnostic figures.
7. Run a separate event-stream simulation to demonstrate repeated inference and local alert/log writing.

## Repository map

```text
cloud-log-anomaly-detection/
├── README.md
├── PROJECT_METADATA.md
├── CITATION.cff
├── LICENSE
├── requirements.txt
├── .gitignore
├── .gitattributes
├── config/
│   └── experiment.json
├── data/
│   ├── README.md
│   ├── processed/
│   ├── raw/
│   └── sample/
├── docs/
│   ├── README.md
│   ├── research_proposal.md
│   ├── problem_statement.md
│   ├── research_objectives.md
│   ├── literature_review.md
│   ├── system_architecture.md
│   ├── proposed_methodology.md
│   ├── data_dictionary.md
│   ├── algorithm_design.md
│   ├── experimental_setup.md
│   ├── experimental_results.md
│   ├── statistical_validity.md
│   ├── implementation_details.md
│   ├── model_card.md
│   ├── limitations.md
│   ├── threat_model.md
│   ├── future_enhancements.md
│   ├── installation_and_execution.md
│   └── references.md
├── models/
├── notebooks/
├── results/
│   ├── graphs/
│   └── reports/
├── screenshots/
├── src/
│   ├── anomaly_detection.py
│   └── realtime_monitor.py
├── tests/
└── deployment/
```

## Quick start

Python 3.10+ is recommended. Run from the repository root.

### 1. Create an environment

```bash
python -m venv .venv
```

Linux/macOS:
```bash
source .venv/bin/activate
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Train and evaluate

```bash
python src/anomaly_detection.py
```

The script writes:
- `data/processed/cloud_activity_dataset.csv`
- `models/isolation_forest_model.joblib`
- `results/evaluation_metrics.json`
- `results/detection_results.csv`
- `results/reports/classification_report.txt`
- `results/graphs/confusion_matrix.png`
- `results/graphs/activity_distributions.png`

### 4. Run the monitoring simulation

```bash
python src/realtime_monitor.py
```

This generates up to 60 simulated events, one second apart. It writes JSON-lines records to `results/application.log` and rows to `results/anomaly_alerts.csv`. Stop with `Ctrl+C`. This is a demonstration of repeated inference, not a live service.

### 5. Run tests

```bash
pytest -q
```

## Experimental configuration

The committed training implementation uses seven numerical features, 6,000 generated normal records, 600 generated anomaly records, a 25% holdout of normal records, and an Isolation Forest with 200 trees, `contamination=0.08`, and `random_state=42`. See `config/experiment.json` and the methodology documents for details.

## Recorded evaluation

A recorded run produced accuracy **0.9367**, precision **0.8186**, recall **1.0000**, and F1-score **0.9002** on 2,100 held-out synthetic observations (1,500 normal and 600 simulated anomalies). The corresponding confusion matrix was TN=1,367, FP=133, FN=0, TP=600. Runtime is hardware/environment dependent.

These values are not a claim about real cloud workloads. Re-run the code and treat the generated metrics JSON and artifacts from that run as authoritative. Read `docs/experimental_results.md` and `docs/statistical_validity.md` before interpreting them.

## Reproducibility checklist

- [ ] Record Python, OS, CPU, and package versions.
- [ ] Run the training script from a clean environment.
- [ ] Preserve the generated metrics JSON, prediction CSV, and plots together.
- [ ] Confirm dataset row counts, labels, and confusion matrix.
- [ ] Record the exact Git commit hash used for the run.
- [ ] Do not mix monitoring-simulation outputs with offline test metrics.
- [ ] Add only genuine screenshots/logs from your own execution.

## Documentation guide

Start at [`docs/README.md`](docs/README.md). The documents cover the research question, literature background, methodology, feature definitions, model design, experiment, result interpretation, validity threats, model card, security, limitations, and future research.

## Academic integrity and security

No supervisor approval, institutional endorsement, publication, or production deployment is claimed. Verify bibliographic references and institutional formatting rules before submission. Never commit credentials, access tokens, `.env` files, private keys, or `.pem` files.

## Citation

See [`CITATION.cff`](CITATION.cff) and [`docs/references.md`](docs/references.md).

## Comparative research experiments

Run the expanded offline benchmark:
```bash
python src/comparative_experiments.py
```
It compares Isolation Forest, Local Outlier Factor, and One-Class SVM across five split seeds and generates per-seed metrics, mean/std summaries, a precision-recall curve, and Isolation Forest threshold-sensitivity analysis. See `docs/comparative_experiments.md`.

Planned but not implemented: public real-world dataset evaluation, live AWS CloudWatch ingestion, and root-cause analysis. See `docs/research_roadmap.md`.
