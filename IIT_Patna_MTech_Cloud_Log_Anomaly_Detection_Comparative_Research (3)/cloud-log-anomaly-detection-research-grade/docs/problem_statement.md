# Problem statement

## Context
Operational cloud environments produce multiple telemetry streams. Manual inspection of every metric is difficult at scale, while simplistic per-metric thresholds can miss multivariate patterns and can generate noisy alerts.

## Problem
A proof-of-concept is needed to test whether a machine-learning outlier detector can learn a baseline from normal telemetry and identify observations that differ from that baseline.

## Formal task
Let an observation be a vector x in R^7 containing seven numerical telemetry features. Given a training set X_train sampled only from the synthetic normal class, learn an anomaly scoring function s(x). For a selected decision threshold, produce a binary prediction y_hat in {0,1}, where 1 denotes anomaly. Evaluate predictions against held-out synthetic labels.

## Assumptions
- The generated data distributions are controlled by the code and random seed.
- The seven features are numerical and available for every generated record.
- Synthetic anomaly examples represent deliberately elevated or unusual metric values.
- The test set is independent at the record level under the implemented random split, but not necessarily representative of real temporal or host-level dependence.

## Success criteria
Successful execution means the pipeline generates the dataset, fits the model, writes predictions and metrics, and creates diagnostic plots. Research performance is described with precision, recall, F1-score, confusion matrix, and accuracy. No single metric is sufficient to establish operational usefulness.
