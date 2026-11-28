import importlib.util
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "src" / "anomaly_detection.py"

spec = importlib.util.spec_from_file_location("anomaly_detection", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_generated_dataset_shape_and_columns():
    data = module.generate_dataset()
    assert data.shape == (6600, 8)
    assert set(module.FEATURES).issubset(data.columns)
    assert "actual_label" in data.columns


def test_generated_dataset_label_counts():
    data = module.generate_dataset()
    counts = data["actual_label"].value_counts().to_dict()
    assert counts == {0: 6000, 1: 600}


def test_generated_dataset_has_no_missing_values():
    data = module.generate_dataset()
    assert not data.isna().any().any()
