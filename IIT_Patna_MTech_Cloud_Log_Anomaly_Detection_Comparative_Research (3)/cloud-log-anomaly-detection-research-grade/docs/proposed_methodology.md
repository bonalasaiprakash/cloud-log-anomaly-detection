# Proposed methodology

## Research design
A quantitative, controlled simulation experiment is used. Synthetic data makes the generation process reproducible and permits known labels for evaluation. It also introduces a major external-validity limitation: generated distributions are not a substitute for production traces.

## Feature construction
Each record contains CPU, memory, disk, error-rate, request-rate, failed-login, and response-time indicators. Normal and anomaly classes are generated from different distributions. The anomaly generator deliberately shifts several features to create a detectable contrast. This design tests pipeline behaviour but may make the task easier than naturally occurring anomalies.

## Dataset partition
The generator creates 6,000 normal records and 600 anomaly records. Of the normal records, 25% (1,500) are held out. The remaining 4,500 normal records form the training set. All 600 anomaly records are placed in the test set. Therefore the test set has 2,100 records: 1,500 normal and 600 anomalies.

## Model fitting
Isolation Forest is fitted only on the 4,500 normal training rows. No anomaly labels or anomaly rows are used during fitting. The implementation uses 200 trees, contamination 0.08, and random state 42.

## Prediction mapping
scikit-learn returns +1 for an inlier and -1 for an outlier. The project maps -1 to binary anomaly label 1 and +1 to normal label 0.

## Evaluation
Metrics are computed on the combined held-out test set. The confusion matrix uses class order normal (0), anomaly (1). Accuracy, precision, recall, F1, and classification report are saved. A single random split is not sufficient for a robust estimate of generalization; repeated seeds and confidence intervals are recommended future work.

## Monitoring demonstration
A separate script generates 60 events and injects an artificial anomaly at every tenth event. Each event is passed to the saved model. This demonstrates inference and local record writing. It is not a benchmark: event distributions differ from training distributions and there is no labelled statistical evaluation of the stream.
