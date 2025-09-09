import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\Rishwanth\Desktop\1\final_dataset.csv")

# Subscription distribution
subscription_dist = df['SubscriptionType'].value_counts()

# Churn rates by subscription type
churn_rate_sub = df.groupby('SubscriptionType')['Churned'].apply(lambda x: (x == 'Yes').mean())

# Usage patterns - hours watched distribution
usage_patterns = df['HoursWatched'].describe()

# Churned vs retained customers - descriptive stats
churned_df = df[df['Churned'] == 'Yes']
retained_df = df[df['Churned'] == 'No']

churned_stats = churned_df.describe()
retained_stats = retained_df.describe()

# Visualize Subscription distribution
plt.figure(figsize=(8,5))
sns.countplot(data=df, x='SubscriptionType', order=subscription_dist.index)
plt.title('Subscription Type Distribution')
plt.xlabel('Subscription Type')
plt.ylabel('Count')
plt.tight_layout()
plt.show()

# Visualize churn rate by subscription type
churn_rate_sub.plot(kind='bar', title='Churn Rate by Subscription Type')
plt.ylabel('Churn Rate')
plt.tight_layout()
plt.show()

# Visualize Hours Watched distribution by churn
plt.figure(figsize=(10,6))
sns.boxplot(data=df, x='Churned', y='HoursWatched')
plt.title('Hours Watched by Churn Status')
plt.tight_layout()
plt.show()

# Visualize Monthly Spend vs Hours Watched colored by churn
plt.figure(figsize=(10,6))
sns.scatterplot(data=df, x='HoursWatched', y='MonthlySpend', hue='Churned', alpha=0.6)
plt.title('Monthly Spend vs Hours Watched by Churn Status')
plt.tight_layout()
plt.show()

# Print key summary statistics
print("Subscription distribution:\n", subscription_dist)
print("\nChurn rates by subscription:\n", churn_rate_sub)
print("\nUsage patterns (Hours Watched):\n", usage_patterns)
print("\nChurned customers stats:\n", churned_stats)
print("\nRetained customers stats:\n", retained_stats)
