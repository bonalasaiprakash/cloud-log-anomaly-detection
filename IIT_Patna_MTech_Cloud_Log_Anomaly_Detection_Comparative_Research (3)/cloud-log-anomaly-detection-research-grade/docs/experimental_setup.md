# Experimental setup

## Software
The project uses Python with NumPy, pandas, scikit-learn, Matplotlib, joblib, and pytest. Exact versions should be captured from the environment used for a final reported run (`python --version` and `pip freeze`).

## Dataset
- Normal population: 6,000 rows.
- Simulated anomaly population: 600 rows.
- Total: 6,600 rows.
- Predictors: seven numerical telemetry indicators.
- Label: `actual_label`, with 0=normal and 1=simulated anomaly.
- Generator random state: 42.

## Split
Normal records are split with `test_size=0.25` and `random_state=42`: 4,500 train and 1,500 test. All 600 anomaly records are added to the test set. Total test size is 2,100.

## Estimator
`IsolationForest(n_estimators=200, contamination=0.08, random_state=42, n_jobs=-1)`.

## Procedure
1. Generate and save the dataset.
2. Select the normal population.
3. Split normal rows into training and holdout subsets.
4. Fit on normal training predictors only.
5. Predict on combined held-out normal and simulated anomaly predictors.
6. Convert predictions to 0/1 labels.
7. Compute metrics and confusion matrix.
8. Save model and outputs.

## Reproduction commands
```bash
python -m pip install -r requirements.txt
python src/anomaly_detection.py
pytest -q
```

## Reporting requirements
Preserve the exact code revision, dependency versions, generated metrics JSON, predictions, and figures. A rerun should overwrite generated artifacts; archive each experiment separately if comparing multiple configurations.
