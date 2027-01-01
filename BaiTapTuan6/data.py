import os
import numpy as np
from PIL import Image

IMG_SIZE = (116, 98)  # (cao, rong)

# 9 anh nay trung y het voi 1 anh khac cua cung nguoi trong bo Yale goc,
# bo ra de khong co anh nao vua nam trong train vua nam trong test
DUPLICATES = [
    'subject02.noglasses', 'subject03.noglasses', 'subject04.sad',
    'subject06.noglasses', 'subject07.noglasses', 'subject08.glasses',
    'subject09.noglasses', 'subject12.noglasses', 'subject14.noglasses',
]


def load_faces(folder='yalefaces'):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(base_dir, folder)

    X, y, names = [], [], []
    for fname in sorted(os.listdir(folder)):
        name = fname.replace('.pgm', '')  # vd: subject01.happy
        if not fname.endswith('.pgm') or name in DUPLICATES:
            continue
        img = Image.open(os.path.join(folder, fname)).convert('L')
        X.append(np.array(img).flatten() / 255.0)
        y.append(int(name[7:9]))
        names.append(name)

    return np.array(X), np.array(y), np.array(names)


def split_train_test(y, n_test=3, seed=42):
    # moi nguoi lay ngau nhien n_test anh lam test, con lai lam train
    rng = np.random.default_rng(seed)
    train_idx, test_idx = [], []
    for person in np.unique(y):
        idx = rng.permutation(np.where(y == person)[0])
        test_idx.extend(idx[:n_test])
        train_idx.extend(idx[n_test:])
    return np.array(train_idx), np.array(test_idx)
