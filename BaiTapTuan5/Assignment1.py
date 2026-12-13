import numpy as np
from Kmean import Kmeans
import matplotlib.pyplot as plt
X_1 = np.random.multivariate_normal(
    (2,2),
    ((1,0),(0,1)),
    size = 200
)

X_2 = np.random.multivariate_normal(
    (8,3),
    ((1,0),(0,1)),
    size = 200
)
X_3 = np.random.multivariate_normal(
    (3,6),
    ((1,0),(0,1)),
    size = 200
)

X = np.concatenate([X_1,X_2,X_3] , axis = 0)

model = Kmeans(3)


centroids,labels = model.fit(X)

plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis', s=20, alpha=0.7)
plt.scatter(centroids[:, 0], centroids[:, 1], c='red', marker='X', s=200, label='Centroids')
plt.legend()
plt.title('K-Means Clustering')
plt.show()
