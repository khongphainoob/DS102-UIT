import os
import numpy as np
import pandas as pd


def mean_squared_error(y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)


def root_mean_squared_error(y_true, y_pred):
    return np.sqrt(mean_squared_error(y_true, y_pred))


def mean_absolute_error(y_true, y_pred):
    return np.mean(np.abs(y_true - y_pred))


def r2_score(y_true, y_pred):
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    return 1.0 - (ss_res / (ss_tot + 1e-12))


def standardize_features(X_tr, X_te):
    mean = np.mean(X_tr, axis=0)
    std = np.std(X_tr, axis=0)
    std_adj = np.where(std == 0, 1.0, std)

    X_tr_std = (X_tr - mean) / std_adj
    X_te_std = (X_te - mean) / std_adj
    return X_tr_std, X_te_std, mean, std_adj


def load_forest_fires(csv_path='forest+fires/forestfires.csv', train_ratio=0.8, seed=42):
    if not os.path.exists(csv_path):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(base_dir, csv_path)

    df = pd.read_csv(csv_path)
    df_encoded = pd.get_dummies(df, columns=['month', 'day'], drop_first=True, dtype=float)

    X = df_encoded.drop(columns=['area']).values
    y = df_encoded['area'].values

    np.random.seed(seed)
    n_samples = len(X)
    indices = np.random.permutation(n_samples)
    train_size = int(train_ratio * n_samples)

    train_idx, test_idx = indices[:train_size], indices[train_size:]
    X_train, y_train = X[train_idx], y[train_idx]
    X_test, y_test = X[test_idx], y[test_idx]
    return df, df_encoded, X_train, y_train, X_test, y_test


class LinearRegressionNumPy:
    def __init__(self, fit_intercept=True):
        self.fit_intercept = fit_intercept
        self.coef_ = None
        self.intercept_ = None
        self.beta_ = None

    def fit(self, X, y):
        X = np.asarray(X, dtype=np.float64)
        y = np.asarray(y, dtype=np.float64)

        if self.fit_intercept:
            ones = np.ones((X.shape[0], 1))
            X_b = np.hstack([ones, X])
        else:
            X_b = X

        XT_X = X_b.T @ X_b
        XT_y = X_b.T @ y
        self.beta_ = np.linalg.pinv(XT_X) @ XT_y

        if self.fit_intercept:
            self.intercept_ = self.beta_[0]
            self.coef_ = self.beta_[1:]
        else:
            self.intercept_ = 0.0
            self.coef_ = self.beta_
        return self

    def predict(self, X):
        X = np.asarray(X, dtype=np.float64)
        return X @ self.coef_ + self.intercept_

    def score(self, X, y):
        return r2_score(y, self.predict(X))
