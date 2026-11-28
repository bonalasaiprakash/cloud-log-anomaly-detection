# Reproducibility record

## Fixed experiment settings
See `config/experiment.json`. The training script uses a fixed NumPy seed and fixed scikit-learn random state.

## Reproduction
```bash
python -m pip install -r requirements.txt
python src/anomaly_detection.py
pytest -q
```

## Record the environment
```bash
python --version
python -m pip freeze > results/reports/environment-pip-freeze.txt
git rev-parse HEAD
```

## Artifact integrity
For a formal submission, compute and archive SHA-256 hashes for the dataset, model, metrics, predictions, and figures. Keep a separate directory for each experiment configuration rather than overwriting prior results.

## Interpretation
Deterministic random seeds improve repeatability but do not guarantee bit-for-bit identical outputs across all operating systems, dependency versions, and numerical libraries. Always report the environment.
