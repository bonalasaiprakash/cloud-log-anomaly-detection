# Performance analysis

## Metric definitions

- **Accuracy:** fraction of all test observations classified correctly.
- **Precision:** fraction of observations predicted as anomalies that are labelled anomalies.
- **Recall:** fraction of labelled anomalies that are detected.
- **F1-score:** harmonic mean of precision and recall.
- **Confusion matrix:** counts true negatives (TN), false positives (FP), false negatives (FN) and true positives (TP).

## Analysis of recorded offline result
The historical confusion matrix contains TN=1,367, FP=133, FN=0 and TP=600. No simulated anomaly was missed in that recorded test run, while 133 normal observations were incorrectly flagged. This explains the combination of perfect recall and precision below 1.0. In an operational system, false positives can increase investigation workload; false negatives can allow faults or attacks to go unnoticed.

## Runtime
The previously recorded combined fit-and-prediction duration was 0.4959 seconds. It is an environment-specific measurement, not a guaranteed latency or throughput figure. It does not include data collection, network transfer, log parsing, cloud API calls or alert delivery.

## Monitoring demonstration
The monitor uses a separate generator whose normal ranges differ from the training normal distribution. This introduces distribution shift. Consequently, the monitoring demonstration can flag non-injected events. Do not compute or advertise a real-time accuracy score from this script because the generated event stream is not evaluated as a controlled labelled test set.

## Generalization
The synthetic generator deliberately creates separable normal and anomaly ranges. Real workloads may overlap, drift over time, have correlated services, contain missing values and exhibit context-dependent anomalies. Evaluation on representative, permissioned and independently labelled operational data is required before drawing deployment conclusions.
