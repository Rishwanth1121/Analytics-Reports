import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# -------------------------
# Load dataset

df = pd.read_csv(r"C:\Users\Rishwanth\Desktop\3.csv") 

# Drop missing values for clustering
df_cluster = df.dropna(subset=['Age', 'PurchaseAmount'])[['Age', 'PurchaseAmount']]

# -------------------------
# Scale features
# -------------------------
scaler = StandardScaler()
scaled_features = scaler.fit_transform(df_cluster)

# -------------------------
# Apply K-Means
# -------------------------
kmeans = KMeans(n_clusters=3, random_state=42)
df_cluster['Cluster'] = kmeans.fit_predict(scaled_features)

# -------------------------
# Visualize Clusters with Colorbar
# -------------------------
plt.figure(figsize=(8,6))
scatter = plt.scatter(df_cluster['Age'], df_cluster['PurchaseAmount'], 
                      c=df_cluster['Cluster'], cmap='viridis', s=60)

plt.xlabel("Age")
plt.ylabel("PurchaseAmount")
plt.title("Customer Segmentation (Scaled Features)")

# Add colorbar as legend
cbar = plt.colorbar(scatter)
cbar.set_label('Cluster')

plt.show()

# -------------------------
# Numerical Cluster Analysis
# -------------------------
print("\nCluster Analysis (Unscaled Features):")
cluster_summary = df_cluster.groupby('Cluster').agg(
    Count=('Cluster', 'size'),
    Avg_Age=('Age', 'mean'),
    Avg_PurchaseAmount=('PurchaseAmount', 'mean')
)
print(cluster_summary)

print("\nCluster Centers (Scaled Space):")
print(kmeans.cluster_centers_)
