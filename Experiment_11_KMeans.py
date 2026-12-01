# K-Means clustering on multidimensional Wine dataset (Assignment 11)
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score

wine = load_wine()
X_scaled = StandardScaler().fit_transform(wine.data)

model = KMeans(n_clusters=3, random_state=42, n_init=10)
labels = model.fit_predict(X_scaled)
print("Silhouette Score:", silhouette_score(X_scaled, labels))

# PCA is used to display the multidimensional clusters in 2D.
X_2d = PCA(n_components=2).fit_transform(X_scaled)
plt.scatter(X_2d[:, 0], X_2d[:, 1], c=labels, cmap="viridis", s=45)
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("K-Means Clustering - Wine Dataset (PCA Visualization)")
plt.colorbar(label="Cluster")
plt.tight_layout()
plt.show()
