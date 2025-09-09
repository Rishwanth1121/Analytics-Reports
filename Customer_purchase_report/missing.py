import pandas as pd
import numpy as np

data = pd.read_csv(r"C:\Users\Rishwanth\Desktop\1.csv")

print("Missing values:")
print(data.isnull().sum())


data['Age'] = data.groupby(['Location', 'Gender'])['Age'].transform(
    lambda x: x.fillna(x.median())
)

data['Age'].fillna(data['Age'].median(), inplace=True)
data['Age'] = data['Age'].astype(int)

def fill_gender(row):
    if pd.isnull(row['Gender']):
        mode_gender = data[(data['Age'] == row['Age']) & (data['Location'] == row['Location'])]['Gender'].mode()
        if len(mode_gender) > 0:
            return mode_gender[0]
        else:
            return data['Gender'].mode()[0]
    else:
        return row['Gender']

data['Gender'] = data.apply(fill_gender, axis=1)


data['PurchaseAmount'] = data.groupby('Location')['PurchaseAmount'].transform(
    lambda x: x.fillna(x.median())
)

data['PurchaseAmount'].fillna(data['PurchaseAmount'].median(), inplace=True)

data.to_csv("2.csv", index=False)
