import pandas as pd

customers_df = pd.read_csv('customers.csv')
feedback_df = pd.read_csv('feedback.csv')
viewing_transactions_df = pd.read_csv('viewing_transactions.csv')

print("Missing values in customers.csv:")
print(customers_df.isnull().sum())

print("\nMissing values in feedback.csv:")
print(feedback_df.isnull().sum())

print("\nMissing values in viewing_transactions.csv:")
print(viewing_transactions_df.isnull().sum())
