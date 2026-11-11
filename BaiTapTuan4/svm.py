import numpy as np


class SoftMarginSVM_SGD:
    def __init__(self, C=1.0, lr=1.0, epochs=30, batch_size=64):
        self.C = C
        self.lr = lr
        self.epochs = epochs
        self.batch_size = batch_size
        self.w = None
        self.b = 0.0

    def fit(self, X, y):
        np.random.seed(42)
        n, d = X.shape
        self.w = np.zeros(d, dtype=np.float32)
        self.b = 0.0
        reg = 1.0 / (n * self.C)

        for epoch in range(self.epochs):
            idx = np.random.permutation(n)
            lr_t = self.lr / (1.0 + 0.05 * epoch)

            for start in range(0, n, self.batch_size):
                b_idx = idx[start:start + self.batch_size]
                Xb, yb = X[b_idx], y[b_idx]

                margins = yb * (Xb @ self.w + self.b)
                mask = margins < 1.0

                dw = reg * self.w
                db = 0.0
                if np.any(mask):
                    dw -= (yb[mask] @ Xb[mask]) / len(yb)
                    db -= float(np.sum(yb[mask])) / len(yb)

                self.w -= lr_t * dw
                self.b -= lr_t * db

        return self

    def predict(self, X):
        preds = np.sign(X @ self.w + self.b)
        preds[preds == 0] = 1.0
        return preds
