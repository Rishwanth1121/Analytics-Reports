from scipy.stats import ttest_ind
import pandas as pd

df = pd.read_csv(r"C:\Users\Rishwanth\Desktop\3.csv") 

# Drop missing values in Gender and PurchaseAmount
df_gender = df.dropna(subset=['Gender', 'PurchaseAmount'])

# Separate Male and Female purchase amounts
male_purchase = df_gender[df_gender['Gender'] == 'Male']['PurchaseAmount']
female_purchase = df_gender[df_gender['Gender'] == 'Female']['PurchaseAmount']

# Perform independent t-test
t_stat, p_value = ttest_ind(male_purchase, female_purchase, equal_var=False)  # Welch's t-test

print("T-statistic:", t_stat)
print("P-value:", p_value)

if p_value < 0.05:
    print("Result: Significant difference in PurchaseAmount between genders")
else:
    print("Result: No significant difference in PurchaseAmount between genders")

# Drop missing values in Age and PurchaseAmount
df_age = df.dropna(subset=['Age', 'PurchaseAmount'])

# Calculate correlation
correlation = df_age['Age'].corr(df_age['PurchaseAmount'])
print("Correlation between Age and PurchaseAmount:", correlation)

