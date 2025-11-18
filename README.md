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

The following visualizations illustrate the racial bias found in the COMPAS dataset.

### Distribution of COMPAS Scores

This chart shows the distribution of the COMPAS decile scores (from 1 to 10) for both African-American and Caucasian individuals.

![Disparate Impact](visualizations/score_distribution.png)

*The distribution for African-Americans is skewed towards higher scores (higher risk), while the distribution for Caucasians is skewed towards lower scores. This visual evidence suggests a disparity in how risk is assigned across racial groups.*

### False Positive Rate (FPR) Comparison

This visualization compares the False Positive Rates between the two groups. A false positive occurs when an individual who did not recidivate is incorrectly classified as high-risk.

![False Positive Rate Difference](visualizations/fpr_comparison.png)

*As shown, the False Positive Rate for the African-American group is substantially higher than for the Caucasian group. This means that African-Americans who will not re-offend are incorrectly flagged as high-risk at a much higher rate than Caucasians.*

### Key Fairness Metrics Summary

This chart provides a summary of three key group fairness metrics calculated by the audit.

![Key Fairness Metrics Summary](visualizations/metric_summary.png)

*This summary highlights the core findings: a **Disparate Impact** value less than 1, a positive **FPR Difference** (indicating higher false positives for the unprivileged group), and a negative **FNR Difference** (indicating higher false negatives for the privileged group). Together, these metrics point to systemic bias in the COMPAS scores.*

## How to Run

1. Install dependencies: `pip install -r requirements.txt`
2. Run the script: `python bias_audit.py`
3. View outputs: Metrics printed to console, visualizations in `visualizations/`, and reports in `README.md` and `REPORT.md`.
