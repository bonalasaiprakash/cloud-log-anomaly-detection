from pathlib import Path
import ast

ROOT = Path(__file__).resolve().parents[1]


def test_monitoring_script_is_valid_python():
    source = (ROOT / "src" / "realtime_monitor.py").read_text(encoding="utf-8")
    ast.parse(source)


def test_monitoring_script_contains_required_feature_names():
    source = (ROOT / "src" / "realtime_monitor.py").read_text(encoding="utf-8")
    for feature in [
        "cpu_usage", "memory_usage", "disk_usage",
        "error_rate", "request_rate", "failed_logins",
        "response_time_ms"
    ]:
        assert feature in source
