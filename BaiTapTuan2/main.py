from sklearn.linear_model import LogisticRegression as SklearnLogisticRegression
from sklearn.metrics import classification_report
from data import load_mnist, get_binary_mnist, get_multiclass_mnist, binary_metrics
from models import LogisticRegression, SoftmaxRegression


if __name__ == '__main__':
    x_train, y_train, x_test, y_test = load_mnist()

    X_train_bin, y_train_bin, X_test_bin, y_test_bin = get_binary_mnist(x_train, y_train, x_test, y_test)
    model_lr = LogisticRegression(lr=0.5, epochs=100)
    model_lr.fit(X_train_bin, y_train_bin)
    acc, prec, rec, f1 = binary_metrics(y_test_bin, model_lr.predict(X_test_bin))
    print(f'Bai 1 - Acc: {acc:.4f}, Precision: {prec:.4f}, Recall: {rec:.4f}, F1: {f1:.4f}')

    X_train_multi, y_train_multi, X_test_multi, y_test_multi = get_multiclass_mnist(x_train, y_train, x_test, y_test)
    model_softmax = SoftmaxRegression(lr=0.5, epochs=100)
    model_softmax.fit(X_train_multi, y_train_multi)
    print('Bai 2 - Softmax NumPy:')
    print(classification_report(y_test_multi, model_softmax.predict(X_test_multi), digits=4))

    sk_bin = SklearnLogisticRegression(max_iter=200).fit(X_train_bin, y_train_bin)
    print('Bai 3 - Sklearn Binary:')
    print(classification_report(y_test_bin, sk_bin.predict(X_test_bin), digits=4))

    sk_multi = SklearnLogisticRegression(max_iter=100, solver='lbfgs').fit(X_train_multi, y_train_multi)
    print('Bai 3 - Sklearn Multiclass:')
    print(classification_report(y_test_multi, sk_multi.predict(X_test_multi), digits=4))
