import numpy as np
from data import load_faces, split_train_test
from pca import PCA, predict_nearest


def run(X, y, seed, n_components=20):
    train_idx, test_idx = split_train_test(y, seed=seed)
    pca = PCA(n_components).fit(X[train_idx])
    Z_train = pca.transform(X[train_idx])
    Z_test = pca.transform(X[test_idx])
    y_pred = predict_nearest(Z_train, y[train_idx], Z_test)
    return pca, test_idx, y_pred


if __name__ == '__main__':
    X, y, names = load_faces()
    print('So anh:', X.shape[0], '| So chieu:', X.shape[1], '| So nguoi:', len(np.unique(y)))

    pca, test_idx, y_pred = run(X, y, seed=42)
    print(f'Bai 2 - 20 thanh phan giu lai {pca.explained_ratio.sum():.2%} phuong sai')
    print(f'Bai 3 - Accuracy: {np.mean(y_pred == y[test_idx]):.4f} ({np.sum(y_pred == y[test_idx])}/{len(test_idx)})')

    accs = []
    for seed in range(20):
        _, test_idx, y_pred = run(X, y, seed)
        accs.append(np.mean(y_pred == y[test_idx]))
    print(f'Bai 3 - Trung binh 20 lan chia: {np.mean(accs):.4f} +- {np.std(accs):.4f}')
