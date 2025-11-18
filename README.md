# COMPAS Recidivism Bias Audit using AI Fairness 360

## Project Goal

This project audits the COMPAS Recidivism Risk Score for racial bias, focusing on disparities between African-American and Caucasian groups. It uses AI Fairness 360 (AIF360) to quantify bias in the dataset and generates visualizations and a report summarizing findings.

## Technical Explanation

### The Problem

The COMPAS score is a risk assessment tool used in the U.S. criminal justice system to predict recidivism. It has been criticized for racial bias, as it may disproportionately flag African-Americans as high-risk compared to Caucasians, leading to unfair sentencing and incarceration.

### The Tool

AI Fairness 360 (AIF360) is an open-source toolkit for detecting and mitigating bias in machine learning models. In this audit, it is used to load the COMPAS dataset into a BinaryLabelDataset object, define privileged and unprivileged groups, and compute fairness metrics.

### Key Metrics

- **Disparate Impact**: The ratio of favorable outcomes (e.g., not flagged as high-risk) for the unprivileged group to the privileged group. A value < 1 indicates bias against the unprivileged group.
- **False Positive Rate Difference**: The difference in false positive rates (FPR) between groups. FPR is the rate at which non-recidivists are incorrectly predicted as recidivists. A positive difference means higher incorrect flagging for the unprivileged group.

## Visualizations

The following visualizations illustrate the racial bias found in the COMPAS dataset based on the fairness metrics.

### Disparate Impact

This chart shows the Disparate Impact, which measures the ratio of favorable outcomes for the unprivileged group (African-American) compared to the privileged group (Caucasian). A value below 0.8 is often considered evidence of adverse impact.

![Disparate Impact](visualizations/disparate_impact.png)

*The chart indicates a significant disparate impact, as the ratio is well below 1.0, suggesting that African-American individuals are less likely to receive a favorable outcome (not being flagged as high-risk) compared to their Caucasian counterparts.*

### False Positive Rate (FPR) Comparison

This visualization compares the False Positive Rates between the two groups. A false positive occurs when an individual who did not recidivate is incorrectly classified as high-risk.

![False Positive Rate Difference](visualizations/fpr_difference.png)

*As shown, the False Positive Rate for the African-American group is substantially higher than for the Caucasian group. This means that African-Americans who will not re-offend are incorrectly flagged as high-risk at a much higher rate than Caucasians.*

## How to Run

1. Install dependencies: `pip install -r requirements.txt`
2. Run the script: `python bias_audit.py`
3. View outputs: Metrics printed to console, visualizations in `visualizations/`, and reports in `README.md` and `REPORT.md`.
