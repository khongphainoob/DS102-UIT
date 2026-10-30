import numpy as np


class LogisticRegression:
    def __init__(self, lr=0.1, epochs=100):
        self.lr = lr
        self.epochs = epochs
        self.losses = []

    def _sigmoid(self, z):
        return 1 / (1 + np.exp(-np.clip(z, -250, 250)))

    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.w = np.zeros(n_features)
        self.b = 0.0
        self.losses = []

        for _ in range(self.epochs):
            z = np.dot(X, self.w) + self.b
            y_pred = self._sigmoid(z)

            loss = -np.mean(y * np.log(y_pred + 1e-15) + (1 - y) * np.log(1 - y_pred + 1e-15))
            self.losses.append(loss)

            dw = np.dot(X.T, (y_pred - y)) / n_samples
            db = np.mean(y_pred - y)

            self.w -= self.lr * dw
            self.b -= self.lr * db

        return self

    def predict(self, X):
        z = np.dot(X, self.w) + self.b
        y_pred = self._sigmoid(z)
        return (y_pred >= 0.5).astype(int)


class SoftmaxRegression:
    def __init__(self, lr=0.5, epochs=100):
        self.lr = lr
        self.epochs = epochs
        self.losses = []

    def _softmax(self, Z):
        exp_Z = np.exp(Z - np.max(Z, axis=1, keepdims=True))
        return exp_Z / np.sum(exp_Z, axis=1, keepdims=True)

    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.n_classes = len(np.unique(y))

        self.W = np.zeros((n_features, self.n_classes))
        self.b = np.zeros(self.n_classes)
        self.losses = []

        Y_onehot = np.zeros((n_samples, self.n_classes))
        Y_onehot[np.arange(n_samples), y] = 1

        for _ in range(self.epochs):
            Z = np.dot(X, self.W) + self.b
            probs = self._softmax(Z)

            loss = -np.mean(np.sum(Y_onehot * np.log(probs + 1e-15), axis=1))
            self.losses.append(loss)

            dW = np.dot(X.T, (probs - Y_onehot)) / n_samples
            db = np.mean(probs - Y_onehot, axis=0)

            self.W -= self.lr * dW
            self.b -= self.lr * db

        return self

    def predict(self, X):
        Z = np.dot(X, self.W) + self.b
        return np.argmax(Z, axis=1)
