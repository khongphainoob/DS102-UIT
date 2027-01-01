import numpy as np


class PCA:
    def __init__(self, n_components):
        self.n_components = n_components

    def fit(self, X):
        N = X.shape[0]
        self.mean = X.mean(axis=0)
        A = X - self.mean  # (N, D)

        # S = A^T A / N co kich thuoc D x D, voi anh thi rat lon.
        # Neu (A A^T / N) v = lambda v thi u = A^T v la vector rieng cua S
        # voi cung lambda, nen chi can giai ma tran N x N.
        eigvals, V = np.linalg.eigh(A @ A.T / N)

        # eigh tra ve tri rieng tang dan -> dao lai, lay M cai lon nhat
        order = np.argsort(eigvals)[::-1][:self.n_components]
        U = A.T @ V[:, order]  # (D, M)

        self.components = U / np.linalg.norm(U, axis=0)
        self.eigenvalues = eigvals[order]
        self.explained_ratio = self.eigenvalues / eigvals.sum()
        return self

    def transform(self, X):
        return (X - self.mean) @ self.components  # (N, M)

    def inverse_transform(self, Z):
        return Z @ self.components.T + self.mean


def predict_nearest(Z_train, y_train, Z_test):
    # gan nhan cua anh train gan nhat trong khong gian PCA
    y_pred = []
    for z in Z_test:
        dist = np.linalg.norm(Z_train - z, axis=1)
        y_pred.append(y_train[np.argmin(dist)])
    return np.array(y_pred)
