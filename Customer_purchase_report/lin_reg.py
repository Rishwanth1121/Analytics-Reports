import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# -------------------------
# Prepare Data
df = pd.read_csv(r"C:\Users\Rishwanth\Desktop\3.csv") 
# ------------------------
# Assuming df is your dataset
df_reg = df.dropna(subset=['Age', 'Gender', 'PurchaseAmount']).copy()

# Encode Gender: Male = 0, Female = 1
df_reg['Gender'] = df_reg['Gender'].map({'Male': 0, 'Female': 1})

X = df_reg[['Age', 'Gender']]
y = df_reg['PurchaseAmount']

# -------------------------
# Train/Test Split
# -------------------------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# -------------------------
# Train Model
# -------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# -------------------------
# Predictions
# -------------------------
y_pred = model.predict(X_test)

# -------------------------
# Evaluate
# -------------------------
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Regression Coefficients:", model.coef_)
print("Intercept:", model.intercept_)
print("Mean Squared Error:", mse)
print("R² Score:", r2)

# -------------------------
# Interpretation
# -------------------------
print("\nInterpretation:")
print(f"- Age coefficient: {model.coef_[0]:.2f} → Expected change in PurchaseAmount per 1 year increase in age.")
print(f"- Gender coefficient: {model.coef_[1]:.2f} → Expected difference in PurchaseAmount between females (1) and males (0).")
print(f"- Intercept: {model.intercept_:.2f} → Baseline PurchaseAmount when Age=0 and Gender=Male.")
