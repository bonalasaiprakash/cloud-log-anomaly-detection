# Research and engineering roadmap

The following are planned extensions, not implemented capabilities.

| Extension | Status | Evidence required before claiming completion |
|---|---|---|
| Real-world log dataset evaluation | Planned | Dataset citation and license, schema/preprocessing, leakage checks, benchmark protocol and saved results |
| Live AWS CloudWatch ingestion | Planned | Least-privilege IAM role, Logs API integration, redacted sample events, integration tests and cost controls |
| Root-cause analysis | Planned | Defined fault taxonomy, labelled incident/root-cause dataset, method and separate evaluation |

## Real-world dataset evaluation
Choose a documented public dataset suitable for log anomaly detection. Record source, license, schema, time range, label semantics and preprocessing. Use time- or entity-aware splits where appropriate to prevent leakage. Keep synthetic and public-dataset results separate.

## AWS CloudWatch integration
Build a separate ingestion adapter. Use an IAM role with least privilege, bounded time windows, pagination, retry/backoff, structured parsing, redaction and explicit cost limits. Never commit credentials or private keys.

## Root-cause analysis
Anomaly detection and root-cause analysis are different tasks. RCA needs diagnostic labels and a separate evaluation (for example, top-k root-cause accuracy where labels permit it). Do not infer a root cause from an anomaly score alone.
