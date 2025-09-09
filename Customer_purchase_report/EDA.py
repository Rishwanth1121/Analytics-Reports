import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load dataset
data = pd.read_csv("customers_with_features.csv")

# =============================
# 1. Univariate Analysis
# =============================

# Age distribution
plt.figure(figsize=(6,4))
sns.histplot(data["Age"], bins=15, kde=True, color="skyblue")
plt.title("Distribution of Age")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

# Gender distribution
plt.figure(figsize=(5,4))
sns.countplot(x="Gender", data=data, palette="pastel")
plt.title("Distribution of Gender")
plt.show()

# PurchaseAmount distribution
plt.figure(figsize=(6,4))
sns.histplot(data["PurchaseAmount"], bins=20, kde=True, color="orange")
plt.title("Distribution of Purchase Amount")
plt.xlabel("PurchaseAmount")
plt.ylabel("Count")
plt.show()

# =============================
# 2. Bivariate Analysis
# =============================

# PurchaseAmount by Gender
plt.figure(figsize=(6,4))
sns.boxplot(x="Gender", y="PurchaseAmount", data=data, palette="Set2")
plt.title("Purchase Amount by Gender")
plt.show()

# Age vs PurchaseAmount
plt.figure(figsize=(7,5))
sns.scatterplot(x="Age", y="PurchaseAmount", data=data, hue="Gender", alpha=0.7)
plt.title("Age vs Purchase Amount")
plt.show()

# =============================
# 3. Outlier Detection
# =============================

# --- Using IQR Method ---
Q1 = data["PurchaseAmount"].quantile(0.25)
Q3 = data["PurchaseAmount"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5*IQR
upper_bound = Q3 + 1.5*IQR

outliers_iqr = data[(data["PurchaseAmount"] < lower_bound) | (data["PurchaseAmount"] > upper_bound)]
print("Outliers detected using IQR:\n", outliers_iqr[["CustomerID","PurchaseAmount"]])

# Treat outliers (optional: cap them)
data["PurchaseAmount_IQR_Capped"] = np.where(
    data["PurchaseAmount"] > upper_bound, upper_bound,
    np.where(data["PurchaseAmount"] < lower_bound, lower_bound, data["PurchaseAmount"])
)

# --- Using Z-score Method ---
from scipy import stats
z_scores = np.abs(stats.zscore(data["PurchaseAmount"]))
outliers_z = data[z_scores > 3]
print("Outliers detected using Z-score:\n", outliers_z[["CustomerID","PurchaseAmount"]])

# =============================
# 4. Correlation Heatmap
# =============================
plt.figure(figsize=(7,5))
sns.heatmap(data.corr(numeric_only=True), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()
