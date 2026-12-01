# PCA + K-Means on Wine dataset (Assignment 10)
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

wine = load_wine()
X = StandardScaler().fit_transform(wine.data)

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)
print("Original features:", wine.data.shape[1])
print("PCA features:", X_pca.shape[1])
print("Explained variance ratio:", pca.explained_variance_ratio_)
print("Total variance retained:", pca.explained_variance_ratio_.sum())

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
clusters = kmeans.fit_predict(X_pca)
print("Silhouette Score:", silhouette_score(X_pca, clusters))

plt.scatter(X_pca[:, 0], X_pca[:, 1], c=clusters, cmap="viridis", s=45)
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("K-Means Clusters on 2D PCA Wine Data")
plt.colorbar(label="Cluster")
plt.tight_layout()
plt.show()

plt.scatter(X_pca[:, 0], X_pca[:, 1], c=wine.target, cmap="viridis", s=45)
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("Actual Wine Classes in 2D PCA Space")
plt.colorbar(label="Actual class")
plt.tight_layout()
plt.show()
