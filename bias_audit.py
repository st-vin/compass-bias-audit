import pandas as pd
import numpy as np
from aif360.datasets import BinaryLabelDataset
from aif360.metrics import BinaryLabelDatasetMetric, ClassificationMetric
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Ensure visualizations folder exists
os.makedirs('visualizations', exist_ok=True)

# 2. 🗃️ Data Preparation
# Loading: Load the COMPAS dataset from the specified URL
url = 'https://raw.githubusercontent.com/propublica/compas-analysis/master/compas-scores-two-years.csv'
df = pd.read_csv(url)

# Cleaning/Filtering: Filter to relevant records
df = df[(df['days_b_screening_arrest'] <= 30) & (df['days_b_screening_arrest'] >= -30)]
df = df[df['is_recid'] != -1]
df = df[df['c_charge_degree'] != 'O']  # Exclude ordinary traffic offenses
df = df.dropna(subset=['decile_score', 'two_year_recid', 'race'])

# Define Variables
protected_attribute = 'race'
label = 'two_year_recid'
favorable_label = 0  # Did not recidivate
unfavorable_label = 1  # Did recidivate
score_column = 'decile_score'

# AIF360 Dataset Object
df_aif = df[[protected_attribute, label, score_column]].copy()
df_aif[protected_attribute] = df_aif[protected_attribute].apply(lambda x: 1 if x == 'African-American' else 0)  # Binary for AIF360

# Binary Classification: Score >= 4 predicts high risk (1)
df_aif['predicted'] = (df_aif[score_column] >= 4).astype(int)

# FIXED: Create datasets with the SAME column names, different values
# Both datasets should have 'race' and 'two_year_recid' columns
df_true = df_aif[['race', 'two_year_recid']].copy()
df_pred = df_aif[['race', 'predicted']].copy()
# CRITICAL FIX: Rename 'predicted' to 'two_year_recid' so datasets have identical structure
df_pred.rename(columns={'predicted': 'two_year_recid'}, inplace=True)

dataset = BinaryLabelDataset(df=df_true, label_names=['two_year_recid'], protected_attribute_names=['race'])
pred_dataset = BinaryLabelDataset(df=df_pred, label_names=['two_year_recid'], protected_attribute_names=['race'])

# Unprivileged Group: African-American (1)
unprivileged_groups = [{'race': 1}]
# Privileged Group: Caucasian (0)
privileged_groups = [{'race': 0}]

# 3. 🔎 Bias Auditing & Analysis
# Initial Bias Metric Calculation
metric = BinaryLabelDatasetMetric(dataset, unprivileged_groups=unprivileged_groups, privileged_groups=privileged_groups)
disparate_impact = metric.disparate_impact()
statistical_parity_difference = metric.statistical_parity_difference()

print(f"Disparate Impact: {disparate_impact}")
print(f"Statistical Parity Difference: {statistical_parity_difference}")

# Performance & Fairness Metric Calculation
class_metric = ClassificationMetric(dataset, pred_dataset, unprivileged_groups=unprivileged_groups, privileged_groups=privileged_groups)
fpr_diff = class_metric.false_positive_rate_difference()
fnr_diff = class_metric.false_negative_rate_difference()
equal_opportunity_diff = class_metric.equal_opportunity_difference()
average_odds_diff = class_metric.average_odds_difference()

print(f"False Positive Rate Difference: {fpr_diff}")
print(f"False Negative Rate Difference: {fnr_diff}")
print(f"Equal Opportunity Difference: {equal_opportunity_diff}")
print(f"Average Odds Difference: {average_odds_diff}")

# 4. 📊 Visualization
# Distribution Plot
plt.figure(figsize=(10, 6))
sns.histplot(data=df[df['race'] == 'African-American'], x=score_column, label='African-American', kde=True, alpha=0.5)
sns.histplot(data=df[df['race'] == 'Caucasian'], x=score_column, label='Caucasian', kde=True, alpha=0.5)
plt.legend()
plt.title('Distribution of COMPAS Decile Scores by Race')
plt.savefig('visualizations/score_distribution.png')
plt.close()

# FPR Comparison Plot
fpr_aa = class_metric.false_positive_rate(privileged=False)
fpr_cauc = class_metric.false_positive_rate(privileged=True)
plt.figure(figsize=(6, 4))
plt.bar(['African-American', 'Caucasian'], [fpr_aa, fpr_cauc])
plt.title('False Positive Rate Comparison')
plt.ylabel('FPR')
plt.savefig('visualizations/fpr_comparison.png')
plt.close()

# Overall Disparity
metrics = {'Disparate Impact': disparate_impact, 'FPR Difference': fpr_diff, 'FNR Difference': fnr_diff}
plt.figure(figsize=(8, 5))
plt.bar(metrics.keys(), metrics.values())
plt.title('Key Fairness Metrics Summary')
plt.ylabel('Value')
plt.savefig('visualizations/metric_summary.png')
plt.close()

print("\n✅ Analysis complete! Visualizations saved to 'visualizations/' folder.")