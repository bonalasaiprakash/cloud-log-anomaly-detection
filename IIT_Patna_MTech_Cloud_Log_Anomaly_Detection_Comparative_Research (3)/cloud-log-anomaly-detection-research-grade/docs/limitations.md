# Limitations

1. **Synthetic data:** all records and labels are generated; no real cloud logs or telemetry are used.
2. **Narrow feature space:** only seven numerical indicators are represented.
3. **No temporal model:** each row is treated as an independent observation; seasonality and event sequences are not learned.
4. **Distribution separation:** anomaly values are deliberately shifted from normal values, potentially making the task easier than real anomaly detection.
5. **Single split:** the reported performance comes from one seeded experiment and does not measure variance across runs.
6. **Contamination sensitivity:** the estimator threshold depends on the configured contamination value.
7. **Monitoring drift:** the event simulator uses a different normal-event generator from the training generator, so false positives may occur.
8. **No live ingestion:** no AWS CloudWatch, CloudTrail, application log stream, or cloud API integration is implemented.
9. **No root-cause analysis:** the model flags unusual rows but does not explain causal factors.
10. **No alert integration:** outputs are local console, JSONL, and CSV files only.
11. **No production controls:** no authentication, multi-tenant isolation, durable queue, service monitoring, or deployment hardening is included.

These are not minor details; they define what the current evidence can support.
