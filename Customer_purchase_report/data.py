import pandas as pd
df = pd.read_csv(r"C:\Users\Rishwanth\Desktop\3.csv") 

df['SignupDate'] = pd.to_datetime(df['SignupDate'], errors='coerce')
df['LastPurchaseDate'] = pd.to_datetime(df['LastPurchaseDate'], errors='coerce')

df.to_csv("4.csv", index=False)