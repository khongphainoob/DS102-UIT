import numpy as np
from sklearn.linear_model import LinearRegression
from model import (
    LinearRegressionNumPy,
    load_forest_fires,
    standardize_features,
    mean_squared_error,
    root_mean_squared_error,
    mean_absolute_error,
    r2_score,
)


if __name__ == '__main__':
    df, df_encoded, X_train, y_train, X_test, y_test = load_forest_fires()

    model_raw = LinearRegressionNumPy().fit(X_train, y_train)
    y_pred_raw = model_raw.predict(X_test)
    print(f'Bai 1 - MSE: {mean_squared_error(y_test, y_pred_raw):.4f}, RMSE: {root_mean_squared_error(y_test, y_pred_raw):.4f}, MAE: {mean_absolute_error(y_test, y_pred_raw):.4f}')

    X_train_std, X_test_std, _, _ = standardize_features(X_train, X_test)
    model_std = LinearRegressionNumPy().fit(X_train_std, y_train)
    y_pred_std = model_std.predict(X_test_std)
    print(f'Bai 2 - MSE: {mean_squared_error(y_test, y_pred_std):.4f}, RMSE: {root_mean_squared_error(y_test, y_pred_std):.4f}, R2: {r2_score(y_test, y_pred_std):.4f}')

    cols = [c for c in df_encoded.columns if c != 'area']
    drop_idx = cols.index('DC')
    model_red = LinearRegressionNumPy().fit(np.delete(X_train_std, drop_idx, axis=1), y_train)
    y_pred_red = model_red.predict(np.delete(X_test_std, drop_idx, axis=1))
    print(f'Bai 3 - MSE: {mean_squared_error(y_test, y_pred_red):.4f}, RMSE: {root_mean_squared_error(y_test, y_pred_red):.4f}')

    sk_model = LinearRegression().fit(X_train_std, y_train)
    y_pred_sk = sk_model.predict(X_test_std)
    diff_w = np.max(np.abs(model_std.coef_ - sk_model.coef_))
    diff_b = np.abs(model_std.intercept_ - sk_model.intercept_)
    print(f'Bai 4 - Lech w: {diff_w:.2e}, Lech b: {diff_b:.2e}')
