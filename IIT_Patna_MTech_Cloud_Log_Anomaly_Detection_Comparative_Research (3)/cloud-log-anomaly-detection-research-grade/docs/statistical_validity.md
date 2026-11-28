# Statistical validity and interpretation

## Construct validity
The features are synthetic numerical indicators. They approximate selected telemetry concepts but do not represent a validated schema from a real cloud provider. “Cloud log” in the project title should not be read as evidence that raw log text is parsed.

## Internal validity
The normal and anomaly classes are generated from deliberately different distributions. This may make anomalies easier to separate than naturally occurring incidents. The test set contains all generated anomalies and a random holdout of normal rows; the experiment is controlled by the generator design.

## External validity
No production workload, public benchmark dataset, or independent organisation's logs are used. Results cannot be generalized to AWS, Azure, GCP, or any production service without external evaluation.

## Statistical uncertainty
A single seeded split gives one point estimate. It does not quantify variation across random seeds, hosts, time periods, or workloads. Future work should use repeated independent seeds, time-based splits, confidence intervals, and external datasets.

## Class prevalence and contamination
The test prevalence is 600/2,100 (approximately 28.6%), while the estimator is configured with contamination 0.08. This parameter affects the estimator's thresholding behaviour and is not an estimate of the test prevalence or real incident rate. Evaluate threshold sensitivity and operational costs before deployment.

## Metric limitations
Precision and recall depend on the selected threshold and class composition. F1 treats precision and recall symmetrically, which may not reflect real incident costs. Add PR-AUC, ROC-AUC where appropriate, false alarms per host-hour, detection delay, and cost-weighted measures in a future study.

## Required wording
Use: “The model achieved the recorded metrics on the generated synthetic held-out test set.”  
Avoid: “The model achieves 93.67% accuracy on cloud logs” or “the system is production accurate.”
