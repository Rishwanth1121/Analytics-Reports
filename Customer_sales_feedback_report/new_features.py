import pandas as pd

df = pd.read_csv(r"C:\Users\Rishwanth\Desktop\1\merged_dataset.csv")

df['SignupDate'] = pd.to_datetime(df['SignupDate'], errors='coerce')
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

reference_date = pd.to_datetime('2025-09-08')

df['Tenure'] = (reference_date - df['SignupDate']).dt.days

last_transaction = df.groupby('CustomerID')['Date'].max().reset_index()
last_transaction['Recency'] = (reference_date - last_transaction['Date']).dt.days

df['MonthlySpend'] = pd.to_numeric(df['MonthlySpend'], errors='coerce')
avg_spend = df.groupby('CustomerID')['MonthlySpend'].mean().reset_index()
avg_spend.rename(columns={'MonthlySpend': 'AvgMonthlySpend'}, inplace=True)

features = df[['CustomerID']].drop_duplicates()
features = features.merge(last_transaction[['CustomerID', 'Recency']], on='CustomerID', how='left')
features = features.merge(avg_spend, on='CustomerID', how='left')

final_df = df.merge(features, on='CustomerID', how='left')

final_df.to_csv(r"C:\Users\Rishwanth\Desktop\1\final_dataset.csv", index=False)
