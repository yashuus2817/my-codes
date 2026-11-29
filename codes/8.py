import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering

# Load dataset
df = pd.read_csv(r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-7,8\Mall_Customers.csv")

# Display first 5 rows
print(df.head())

# Select features
X = df[['Annual Income (k$)', 'Spending Score (1-100)']]

# Standardize data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply Agglomerative Clustering
hc = AgglomerativeClustering(n_clusters=2, linkage='ward')
df['Cluster'] = hc.fit_predict(X_scaled)

# Display cluster assignments
print("\nCluster assignments:")
print(df[['Annual Income (k$)', 'Spending Score (1-100)', 'Cluster']].head())

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from scipy.cluster.hierarchy import dendrogram, linkage

# Load dataset
df = pd.read_csv(r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-7,8\Mall_Customers.csv")

# Select features
X = df[['Annual Income (k$)', 'Spending Score (1-100)']]

# Standardize data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Generate linkage matrix
Z = linkage(X_scaled, method='ward')

# Plot dendrogram
plt.figure(figsize=(12, 6))
dendrogram(Z, truncate_mode='lastp', p=30)

plt.title('Dendrogram for Customer Grouping')
plt.xlabel('Customer Groups')
plt.ylabel('Euclidean Distance')
plt.show()
