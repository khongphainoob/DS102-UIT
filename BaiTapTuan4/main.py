from sklearn.svm import LinearSVC
from dataset import load_data, evaluate
from svm import SoftMarginSVM_SGD


if __name__ == '__main__':
    X_train, y_train = load_data('chest_xray/train')
    X_test, y_test = load_data('chest_xray/test')
    print('Train:', X_train.shape, 'Test:', X_test.shape)

    svm_sgd = SoftMarginSVM_SGD(C=1.0, lr=1.0, epochs=30, batch_size=64)
    svm_sgd.fit(X_train, y_train)
    p1, r1, f1 = evaluate(y_test, svm_sgd.predict(X_test))
    print(f'Bai 3 - SGD: Precision={p1:.4f}, Recall={r1:.4f}, F1={f1:.4f}')

    sk_svm = LinearSVC(C=1.0, loss='hinge', max_iter=2000, random_state=42)
    sk_svm.fit(X_train, y_train)
    p2, r2, f2 = evaluate(y_test, sk_svm.predict(X_test))
    print(f'Bai 4 - Sklearn: Precision={p2:.4f}, Recall={r2:.4f}, F1={f2:.4f}')
