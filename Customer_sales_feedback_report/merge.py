import pandas as pd

customers_df = pd.read_csv(r"C:\Users\Rishwanth\Desktop\1\customers.csv")
feedback_df = pd.read_csv(r"C:\Users\Rishwanth\Desktop\1\feedback.csv")
viewing_transactions_df = pd.read_csv(r"C:\Users\Rishwanth\Desktop\1\viewing_transactions.csv")

merged_df = pd.merge(customers_df, feedback_df, on='CustomerID', how='left')

merged_df = pd.merge(merged_df, viewing_transactions_df, on='CustomerID', how='left')

merged_df.to_csv(r"C:\Users\Rishwanth\Desktop\1\merged_dataset.csv", index=False)
print("Merged dataset saved as 'C:\\Users\\Rishwanth\\Desktop\\1\\merged_dataset.csv'")

