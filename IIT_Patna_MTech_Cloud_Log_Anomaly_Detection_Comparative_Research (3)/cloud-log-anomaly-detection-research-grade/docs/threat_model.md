# Threat model and operational safety

## Assets
Potential future deployment assets include telemetry, model artifacts, credentials, alert records, and infrastructure metadata. In the current prototype, only local synthetic data and files are processed.

## Threats to consider in a future integration
- Credential leakage through source control or logs.
- Malformed or adversarial telemetry values.
- Data poisoning that changes the learned normal baseline.
- Model artifact substitution or untrusted serialized model loading.
- Excessive false positives causing alert fatigue.
- Missing events or timestamp errors in an ingestion pipeline.
- Exposure of host identifiers or sensitive operational metadata.

## Current mitigations
- `.gitignore` excludes `.env`, key files, AWS configuration folders, and common secrets directories.
- The repository should never contain credentials, access tokens, private keys, or production data.
- The model is used only for local inference in the demonstration.
- Predictions are informational; no automated remediation is performed.

## Future controls
Use IAM least privilege, secret management, encrypted transport/storage, input validation, audit logs, artifact integrity checks, access control, retention policies, and human approval for operational actions. These controls are recommendations, not implemented features.
