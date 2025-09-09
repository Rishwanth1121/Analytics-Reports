import pandas as pd
from scipy.stats import chi2_contingency

df = pd.read_csv(r"C:\Users\Rishwanth\Desktop\1\final_dataset.csv")

churn_numeric = df['Churned'].map({'Yes': 1, 'No': 0})

contingency_table = pd.crosstab(df['SubscriptionType'], df['Churned'])
chi2, p_value, dof, expected = chi2_contingency(contingency_table)

print("Chi-square test statistic:", chi2)
print("p-value:", p_value)

correlation_matrix = df[['HoursWatched', 'MonthlySpend']].copy()
correlation_matrix['Churned'] = churn_numeric
correlations = correlation_matrix.corr()

print("Correlation matrix:")
print(correlations)
