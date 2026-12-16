
# Day 10 - Unsupervised Learning and K-Means Clustering

import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Generate sample data
X, _ = make_blobs(
    n_samples=300,
    centers=3,
    cluster_std=1.0,
    random_state=42
)

# Scale the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Create the K-Means model
kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

# Fit the model and assign cluster labels
cluster_labels = kmeans.fit_predict(X_scaled)

# Get cluster centers
centroids = kmeans.cluster_centers_

# Evaluate clustering
inertia = kmeans.inertia_
silhouette = silhouette_score(X_scaled, cluster_labels)

print("Cluster Labels:")
print(cluster_labels[:20])

print("\nInertia:", inertia)
print("Silhouette Score:", silhouette)

print("\nNumber of data points in each cluster:")
for cluster in range(3):
    count = (cluster_labels == cluster).sum()
    print(f"Cluster {cluster}: {count} points")

# Visualize the clusters
plt.figure(figsize=(8, 6))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=cluster_labels,
    cmap="viridis",
    s=40
)

# Plot cluster centroids
plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    marker="X",
    s=250,
    color="red",
    label="Centroids"
)

plt.title("K-Means Clustering")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.legend()
plt.show()
