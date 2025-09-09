import pandas as pd
import random
import faker
 
fake = faker.Faker()
 
# -----------------------------
# 1. Customers Table (300 rows)
# -----------------------------
customers = []
subscription_types = ["Basic", "Standard", "Premium"]
 
for i in range(1, 301):
    customers.append([
        i,
        fake.name(),
        random.randint(18, 65),
        random.choice(["M", "F"]),
        fake.email(),
        fake.date_between(start_date='-5y', end_date='today'),
        random.choice(subscription_types),
        random.choice(["Yes", "No"])
    ])
 
customers_df = pd.DataFrame(customers, columns=[
    "CustomerID", "Name", "Age", "Gender", "Email", "SignupDate", "SubscriptionType", "Churned"
])
customers_df.to_csv(r"C:\Users\Rishwanth\Desktop\1\customers.csv", index=False)

 
# -----------------------------------
# 2. Viewing & Transactions (500 rows)
# -----------------------------------
transactions = []
devices = ["Mobile", "Laptop", "TV", "Tablet"]
 
for t in range(1, 501):
    transactions.append([
        f"T{t:04d}",
        random.randint(1, 300),
        fake.date_between(start_date='-2y', end_date='today'),
        random.randint(0, 40),
        random.choice(devices),
        random.choice([199, 299, 399, 499])
    ])
 
transactions_df = pd.DataFrame(transactions, columns=[
    "TransactionID", "CustomerID", "Date", "HoursWatched", "DeviceType", "MonthlySpend"
])
transactions_df.to_csv(r"C:\Users\Rishwanth\Desktop\1\viewing_transactions.csv", index=False)

 
# -----------------------------
# 3. Feedback Table (300 rows)
# -----------------------------
feedback = []
sentiments = ["Positive", "Negative", "Neutral"]
sample_feedbacks = [
    "Great content, I love it!",
    "Too expensive for what it offers.",
    "Good variety but app is slow.",
    "Amazing shows, best streaming service!",
    "Hardly any new movies, I cancelled.",
    "Decent experience, but can improve."
]
 
for f in range(1, 301):
    feedback.append([
        f"F{f:04d}",
        random.randint(1, 300),
        random.choice(sample_feedbacks),
        random.choice(sentiments)
    ])
 
feedback_df = pd.DataFrame(feedback, columns=[
    "FeedbackID", "CustomerID", "FeedbackText", "Sentiment"
])
feedback_df.to_csv(r"C:\Users\Rishwanth\Desktop\1\feedback.csv", index=False)
 
print("✅ CSV files generated: customers.csv, viewing_transactions.csv, feedback.csv")