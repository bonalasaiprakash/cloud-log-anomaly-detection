# Data dictionary

The generated dataset contains seven predictors and one ground-truth label. Values are synthetic.

| Field | Type | Unit / scale | Interpretation |
|---|---|---|---|
| `cpu_usage` | float | percent | Simulated CPU utilization |
| `memory_usage` | float | percent | Simulated memory utilization |
| `disk_usage` | float | percent | Simulated disk utilization |
| `error_rate` | float | generated rate | Simulated application error intensity |
| `request_rate` | float | requests per interval (synthetic scale) | Simulated request volume |
| `failed_logins` | integer | count per synthetic interval | Simulated failed authentication count |
| `response_time_ms` | float | milliseconds | Simulated response latency |
| `actual_label` | integer | 0 or 1 | 0=normal; 1=simulated anomaly; evaluation only |

## Class generation
Normal records use the distributions defined in `generate_dataset()` in `src/anomaly_detection.py`. Anomaly records use deliberately elevated utilization, error intensity, request rate, failed logins, and latency. Exact distribution parameters are encoded in source; source code is the authoritative specification.

## Data quality
The generator clips several continuous variables to plausible numerical bounds and uses NumPy random generators. The generated file should be checked for missing values, duplicate records, invalid ranges, and class counts before each reported run.

## Important caveat
These columns are telemetry-like features, not parsed log tokens or raw application log messages. The feature values and class labels are simulated, not collected from an organisation or AWS account.
