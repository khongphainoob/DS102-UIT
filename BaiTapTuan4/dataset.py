import os
import numpy as np
from PIL import Image


def load_data(folder='chest_xray/train', img_size=(512, 512)):
    if not os.path.exists(folder):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        folder = os.path.join(base_dir, folder)

    classes = [('NORMAL', -1), ('PNEUMONIA', 1)]
    paths, labels = [], []
    for cls_name, label in classes:
        cls_dir = os.path.join(folder, cls_name)
        for fname in sorted(os.listdir(cls_dir)):
            if fname.lower().endswith(('.jpeg', '.jpg', '.png')) and not fname.startswith('.'):
                paths.append(os.path.join(cls_dir, fname))
                labels.append(label)

    n = len(paths)
    X = np.empty((n, img_size[0] * img_size[1]), dtype=np.float32)
    y = np.array(labels, dtype=np.float32)

    for i, path in enumerate(paths):
        img = Image.open(path).convert('L').resize(img_size)
        vec = np.asarray(img, dtype=np.float32).ravel() / 255.0
        vec /= (np.linalg.norm(vec) + 1e-8)
        X[i] = vec

    return X, y


def evaluate(y_true, y_pred):
    tp = np.sum((y_true == 1) & (y_pred == 1))
    fp = np.sum((y_true == -1) & (y_pred == 1))
    fn = np.sum((y_true == 1) & (y_pred == -1))
    precision = tp / (tp + fp + 1e-12)
    recall = tp / (tp + fn + 1e-12)
    f1 = 2 * precision * recall / (precision + recall + 1e-12)
    return precision, recall, f1
