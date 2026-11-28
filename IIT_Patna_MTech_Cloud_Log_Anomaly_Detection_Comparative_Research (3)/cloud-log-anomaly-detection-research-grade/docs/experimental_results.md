# Experimental results

## Recorded offline evaluation
The recorded experiment produced the following results on 2,100 held-out synthetic observations.

| Metric | Recorded value |
|---|---:|
| Accuracy | 0.9367 |
| Precision | 0.8186 |
| Recall | 1.0000 |
| F1-score | 0.9002 |
| Training observations | 4,500 |
| Test observations | 2,100 |
| Actual simulated anomalies | 600 |
| Predicted anomalies | 733 |
| Fit and prediction time | 0.4959 s in an earlier recorded run |

## Confusion matrix
Rows are actual classes `[NORMAL, ANOMALY]`; columns are predicted classes `[NORMAL, ANOMALY]`.

```text
                 Predicted NORMAL   Predicted ANOMALY
Actual NORMAL          1367                 133
Actual ANOMALY            0                 600
```

Therefore TN=1,367, FP=133, FN=0, TP=600.

## Interpretation
The detector identified all 600 simulated anomalies in this test set, resulting in recall 1.0. It also incorrectly flagged 133 normal observations, reducing precision to 0.8186. In a real monitoring system, false positives can create alert fatigue and increase investigation costs. Accuracy alone would not communicate this operational trade-off.

## Revalidation
These are recorded package-build results, not a universal guarantee. Re-run the committed script and use the resulting `results/evaluation_metrics.json`, `results/detection_results.csv`, report, and plots as the authority for the exact submitted revision. Runtime varies with environment. Do not combine this offline test with the separate event simulator or claim production performance.
