# Installation and execution

## Prerequisites
- Python 3.10 or later.
- pip and virtual-environment support.
- Enough disk space for generated CSV, plots, and model artifact.

## Windows PowerShell
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python src/anomaly_detection.py
pytest -q
python src/realtime_monitor.py
```

## Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python src/anomaly_detection.py
pytest -q
python src/realtime_monitor.py
```

## Execution order
Run training first to create `models/isolation_forest_model.joblib`. Then run the monitoring simulation. The monitor stops after 60 events or when interrupted with Ctrl+C.

## Troubleshooting
- **Module not found:** activate the virtual environment and install requirements.
- **Model file missing:** run the training script before the monitor.
- **Permission denied:** ensure the current user can write to the repository's `data`, `models`, and `results` directories.
- **Different runtime:** record environment details; runtime is hardware dependent.
- **Unexpected alert CSV schema:** archive old monitoring output before rerunning after a schema change.
