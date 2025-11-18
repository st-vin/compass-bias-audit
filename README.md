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

## How to Run

1. Install dependencies: `pip install -r requirements.txt`
2. Run the script: `python bias_audit.py`
3. View outputs: Metrics printed to console, visualizations in `visualizations/`, and reports in `README.md` and `REPORT.md`.
