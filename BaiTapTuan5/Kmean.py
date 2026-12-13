import numpy as np
from scipy.spatial.distance import cdist
class Kmeans : 
    def __init__(self, K: int) -> None : 
        self.K = K
        self.centroids = []
    def init_centroids(self, x : np.ndarray):
        N = x.shape[0]
        return x[np.random.choice(N,self.K,replace = False)]
    def assign_labels(self,X:np.ndarray,) : 
        D = cdist(X, self.centroids, metric = "euclidean") # (N,k)
        return np.argmin(D,axis=1) #(N,)
    def has_conv(self, new_centroids : np.ndarray, centroids : np.ndarray) :
        return np.allclose(new_centroids, centroids)


    def update_centroids(self, X:np.ndarray , labels : np.ndarray) :
        d = X.shape[1]
        centroids = np.zeros((self.K,d))
        for k in range(self.K) : 
            Xk = X[labels == k,:]
            if len(Xk) > 0 :
                 centroids[k] = np.mean(Xk, axis=0)
        return centroids
    def fit(self,X: np.ndarray) -> tuple :
        self.centroids = self.init_centroids(X)
        
        while True : 
           labels = self.assign_labels(X)
           new_centroids = self.update_centroids(X,labels)
           if self.has_conv(new_centroids,self.centroids): 
                 break
           self.centroids = new_centroids
        return self.centroids, labels

