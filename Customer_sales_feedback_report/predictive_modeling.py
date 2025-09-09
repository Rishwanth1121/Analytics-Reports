import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.cluster import KMeans
from sklearn.metrics import classification_report, mean_squared_error

df = pd.read_csv(r"C:\Users\Rishwanth\Desktop\1\final_dataset.csv")

# Data preprocessing
# Churn prediction target encoding
le_churn = LabelEncoder()
df['Churned_encoded'] = le_churn.fit_transform(df['Churned'])

# Encode categorical features for churn prediction
le_gender = LabelEncoder()
df['Gender_encoded'] = le_gender.fit_transform(df['Gender'])
le_subs = LabelEncoder()
df['SubscriptionType_encoded'] = le_subs.fit_transform(df['SubscriptionType'])

# Features for churn prediction
X_churn = df[['Age', 'Gender_encoded', 'SubscriptionType_encoded', 'HoursWatched', 'MonthlySpend', 'Tenure', 'Recency', 'AvgMonthlySpend']].fillna(0)
y_churn = df['Churned_encoded']

# Split dataset for churn classification
X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(X_churn, y_churn, test_size=0.2, random_state=42)

# Train Random Forest classifier for churn prediction
clf = RandomForestClassifier(random_state=42)
clf.fit(X_train_c, y_train_c)

# Predict and evaluate churn
y_pred_c = clf.predict(X_test_c)
print('Churn Prediction Classification Report:')
print(classification_report(y_test_c, y_pred_c))

# Spend prediction (regression)
# Features and target
features_spend = ['Age', 'Gender_encoded', 'SubscriptionType_encoded', 'HoursWatched', 'Tenure', 'Recency', 'AvgMonthlySpend']
X_spend = df[features_spend].fillna(0)
y_spend = df['MonthlySpend'].fillna(df['MonthlySpend'].mean())

# Split dataset for spend regression
X_train_s, X_test_s, y_train_s, y_test_s = train_test_split(X_spend, y_spend, test_size=0.2, random_state=42)

# Train Random Forest regressor for spend prediction
reg = RandomForestRegressor(random_state=42)
reg.fit(X_train_s, y_train_s)

# Predict and evaluate spend
s_pred = reg.predict(X_test_s)
print('\nSpend Prediction Mean Squared Error:')
print(mean_squared_error(y_test_s, s_pred))

# Customer segmentation (clustering)
# Select numeric features for clustering
features_cluster = ['Age', 'HoursWatched', 'MonthlySpend', 'Tenure', 'Recency', 'AvgMonthlySpend']
X_cluster = df[features_cluster].fillna(0)

# Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_cluster)

# KMeans clustering with 4 clusters
kmeans = KMeans(n_clusters=4, random_state=42)
kmeans.fit(X_scaled)

# Add cluster labels to dataframe
df['Cluster'] = kmeans.labels_

print('\nCustomer Segmentation Cluster Counts:')
print(df['Cluster'].value_counts())
