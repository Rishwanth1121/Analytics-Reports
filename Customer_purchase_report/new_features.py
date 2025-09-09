import pandas as pd

# Load dataset from CSV
data = pd.read_csv(r"C:\Users\Rishwanth\Desktop\3.csv") 
# Convert dates (auto-detect)
data["SignupDate"] = pd.to_datetime(data["SignupDate"])
data["LastPurchaseDate"] = pd.to_datetime(data["LastPurchaseDate"])

# Reference date (today)
today = pd.to_datetime("2025-09-07")

# New features
data["TenureDays"] = (today - data["SignupDate"]).dt.days
data["RecencyDays"] = (today - data["LastPurchaseDate"]).dt.days

# Save updated dataset
data.to_csv("customers_with_features.csv", index=False)

print(data.head())
