# Algorithm design

## Isolation Forest intuition
Isolation Forest recursively partitions observations using randomly selected features and split values. Unusual observations tend to be isolated in fewer splits. Across an ensemble of trees, path length is used to derive an anomaly score and a threshold determines the inlier/outlier decision.

## Configuration used
| Parameter | Value | Meaning |
|---|---:|---|
| `n_estimators` | 200 | Number of isolation trees |
| `contamination` | 0.08 | Expected outlier fraction used to set the decision threshold |
| `random_state` | 42 | Reproducibility control |
| `n_jobs` | -1 | Use available CPU cores for fitting |

Other estimator parameters retain scikit-learn defaults. Record the installed scikit-learn version because defaults and implementation details can change across versions.

## Training and inference
Training receives only the seven numerical features from normal training rows. The label column is excluded. At inference, one row with the same feature names and ordering is passed to `predict`.

## Complexity
The practical runtime depends on sample count, feature count, number of trees, hardware, and library implementation. Do not generalize the single observed runtime to other environments. Isolation Forest is suitable as a baseline for tabular anomaly detection; it does not inherently model event order, long-term seasonality, host relationships, or causal dependencies.

## Decision semantics
The model's binary output is a thresholded decision, not a calibrated probability of an incident. An anomaly prediction should be interpreted as a candidate for investigation, not proof of compromise or service failure.
