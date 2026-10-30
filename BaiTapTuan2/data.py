import os
import urllib.request
import numpy as np


def load_mnist(data_path='mnist.npz'):
    if not os.path.exists(data_path):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        local_path = os.path.join(base_dir, data_path)
        if os.path.exists(local_path):
            data_path = local_path
        else:
            print('Dang tai du lieu MNIST...')
            url = 'https://storage.googleapis.com/tensorflow/tf-keras-datasets/mnist.npz'
            urllib.request.urlretrieve(url, local_path)
            data_path = local_path

    with np.load(data_path) as data:
        x_train, y_train = data['x_train'], data['y_train']
        x_test, y_test = data['x_test'], data['y_test']

    return x_train, y_train, x_test, y_test


def get_binary_mnist(x_train, y_train, x_test, y_test):
    mask_train = (y_train == 0) | (y_train == 1)
    mask_test = (y_test == 0) | (y_test == 1)

    X_train_bin = x_train[mask_train].reshape(-1, 28 * 28) / 255.0
    y_train_bin = y_train[mask_train]
    X_test_bin = x_test[mask_test].reshape(-1, 28 * 28) / 255.0
    y_test_bin = y_test[mask_test]
    return X_train_bin, y_train_bin, X_test_bin, y_test_bin


def get_multiclass_mnist(x_train, y_train, x_test, y_test):
    X_train_multi = x_train.reshape(-1, 28 * 28) / 255.0
    X_test_multi = x_test.reshape(-1, 28 * 28) / 255.0
    return X_train_multi, y_train, X_test_multi, y_test


def binary_metrics(y_true, y_pred):
    tp = np.sum((y_true == 1) & (y_pred == 1))
    fp = np.sum((y_true == 0) & (y_pred == 1))
    fn = np.sum((y_true == 1) & (y_pred == 0))

    accuracy = np.mean(y_pred == y_true)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    return accuracy, precision, recall, f1
