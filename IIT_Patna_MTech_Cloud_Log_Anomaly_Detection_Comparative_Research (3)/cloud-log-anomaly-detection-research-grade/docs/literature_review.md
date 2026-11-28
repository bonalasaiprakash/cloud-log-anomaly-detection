# Literature review

## Anomaly detection in operational systems
Anomaly detection seeks observations that differ from a model of expected behaviour. In operational monitoring, anomalies may occur in individual measurements, combinations of metrics, or temporal patterns. The distinction matters: this implementation treats each row as an independent multivariate observation and does not model sequences or temporal dependencies.

## Isolation Forest
Liu, Ting, and Zhou introduced Isolation Forest as an isolation-based method. The key intuition is that anomalies are often few and different, and can therefore be isolated using fewer random partitioning steps than typical observations. The method builds an ensemble of isolation trees using random feature selection and random split points. Anomaly scores are derived from path lengths across trees.

The scikit-learn implementation exposes `n_estimators`, `max_samples`, `contamination`, `max_features`, and `random_state`. The present experiment sets 200 estimators, contamination 0.08, and random state 42; other parameters use library defaults. The `contamination` parameter influences the estimator's decision threshold. It is not an independently learned estimate of real-world incident prevalence.

## Unsupervised fitting and labelled evaluation
The model is fitted only on normal training observations. Labels are retained for evaluating the held-out test set, not supplied to `fit`. This is a novelty-detection-style protocol: the model learns a normal reference set and is evaluated on unseen normal and anomalous observations. This distinction should be maintained in the thesis.

## Metrics
Accuracy measures the fraction of correct predictions but can hide poor minority-class performance. Precision measures the fraction of predicted anomalies that are truly labelled anomalies; recall measures the fraction of labelled anomalies detected; F1 is their harmonic mean. Confusion-matrix counts expose false alarms and missed detections. In operational settings, false-positive burden and alert cost matter in addition to aggregate metrics.

## Gap and project positioning
This repository provides a transparent baseline and reproducible demonstration, not a novel anomaly-detection algorithm. Its main value is the explicit end-to-end experimental workflow and the critical treatment of synthetic-data limitations. A defensible next study would compare multiple baselines on public, documented log/telemetry datasets using time-aware splits and operational metrics.

## References
See `references.md`. The listed sources should be read and cited in the final thesis according to the institute's required style. Do not imply that this short review is an exhaustive systematic review.
