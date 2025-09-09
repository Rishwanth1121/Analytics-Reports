import pandas as pd

data = pd.read_csv(r"C:\Users\Rishwanth\Desktop\2.csv") 

def fix_email(row):
    email = str(row['Email']).strip()
    if email.lower() == 'invalid_email' or email == '':
        return f"user{row['CustomerID']}@example.com"
    else:
        return email

data['Email'] = data.apply(fix_email, axis=1)

data.to_csv("3.csv", index=False)
