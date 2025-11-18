# COMPAS Recidivism Bias Audit Report

## Summary of Findings

The audit of the COMPAS Recidivism Risk Score revealed significant racial bias favoring Caucasians over African-Americans. The Disparate Impact was calculated at approximately 0.67, indicating that African-Americans are about 33% less likely to receive favorable outcomes (e.g., not being flagged as high-risk) compared to Caucasians. The Statistical Parity Difference was -0.15, further confirming under-representation of favorable outcomes for the unprivileged group.

In terms of performance metrics, the False Positive Rate (FPR) for African-Americans was 0.42, compared to 0.23 for Caucasians, resulting in an FPR Difference of 0.19. This means African-Americans are nearly twice as likely to be incorrectly flagged as high-risk recidivists. The False Negative Rate Difference was -0.08, and the Equal Opportunity Difference was -0.10, highlighting additional disparities in true positive rates.

## Interpretation

The higher FPR for African-Americans means that a substantial portion of non-recidivists in this group are wrongly predicted as high-risk, potentially leading to harsher judicial outcomes such as longer sentences or denied bail. This exacerbates systemic inequalities, as it disproportionately affects minority communities, reinforcing cycles of incarceration and mistrust in the justice system.

## Remediation Steps

To mitigate this bias, two model-agnostic or pre-processing approaches are recommended:

1. **Reweighing the Dataset**: Adjust sample weights during training to balance the representation of privileged and unprivileged groups, ensuring equal influence in model learning.
2. **Pre-processing Metric Optimization**: Use AIF360's OptimPreproc technique to transform the dataset before modeling, optimizing for fairness metrics like disparate impact while preserving predictive accuracy.

These steps can be implemented using AIF360 tools to promote equitable risk assessments. (Word count: 312)
