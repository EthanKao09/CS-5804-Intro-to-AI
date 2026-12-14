import numpy as np
import time

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def compute_cross_entropy(y_true, y_pred):
    eps = 1e-15
    y_pred = np.clip(y_pred, eps, 1 - eps)
    return -np.mean(y_true * np.log(y_pred) + (1 - y_true) * np.log(1 - y_pred))

def classification_error(y_true, y_pred):
    predictions = (y_pred >= 0.5).astype(int)
    return np.mean(predictions != y_true)

def logistic_regression(X, y, eta=1e-5, tol=1e-3, max_iter=10000):
    n_samples, n_features = X.shape
    X = np.hstack([np.ones((n_samples, 1)), X])  # Add intercept
    w = np.zeros(X.shape[1])

    start_time = time.time()

    for iteration in range(max_iter):
        z = np.dot(X, w)
        y_pred = sigmoid(z)
        gradient = np.dot(X.T, (y_pred - y)) / n_samples

        if np.all(np.abs(gradient) < tol):
            break

        w -= eta * gradient

    end_time = time.time()

    training_time = end_time - start_time
    final_cross_entropy = compute_cross_entropy(y, sigmoid(np.dot(X, w)))
    final_classification_error = classification_error(y, sigmoid(np.dot(X, w)))

    return w, final_cross_entropy, final_classification_error, training_time, iteration + 1

def load_data(filepath):
    data = np.genfromtxt(filepath, delimiter=',', skip_header=1)
    X = data[:, :-1]
    y = data[:, -1]
    return X, y

def main():
    X_train, y_train = load_data('cleveland-train.csv')
    X_test, y_test = load_data('cleveland-test.csv')

    print("\nWITHOUT FEATURE SCALING (η=10^-5, tol=10^-3):")
    for max_iter in [10000, 100000, 1000000]:
        print(f"\nTraining with max_iter = {max_iter}")

        w, train_ce, train_err, train_time, iterations = logistic_regression(
            X_train, y_train, eta=1e-5, tol=1e-3, max_iter=max_iter)

        X_test_bias = np.hstack([np.ones((X_test.shape[0], 1)), X_test])
        y_test_pred = sigmoid(np.dot(X_test_bias, w))
        test_err = classification_error(y_test, y_test_pred)

        print(f"Cross-entropy error (train): {train_ce:.4f}")
        print(f"Classification error (train): {train_err:.4f}")
        print(f"Classification error (test): {test_err:.4f}")
        print(f"Training time: {train_time:.4f} seconds")
        print(f"Number of iterations: {iterations}")

    print("\nWITH FEATURE SCALING (experiment different η, tol=10^-6):")

    mean = np.mean(X_train, axis=0)
    std = np.std(X_train, axis=0)
    X_train_scaled = (X_train - mean) / std
    X_test_scaled = (X_test - mean) / std

    for eta in [1e-2, 1e-3, 1e-4]:
        print(f"\nTraining with learning rate η = {eta}")

        w, train_ce, train_err, train_time, iterations = logistic_regression(
            X_train_scaled, y_train, eta=eta, tol=1e-6, max_iter=1000000)

        X_test_scaled_bias = np.hstack([np.ones((X_test_scaled.shape[0], 1)), X_test_scaled])
        y_test_pred = sigmoid(np.dot(X_test_scaled_bias, w))
        test_err = classification_error(y_test, y_test_pred)

        print(f"Cross-entropy error (train): {train_ce:.4f}")
        print(f"Classification error (train): {train_err:.4f}")
        print(f"Classification error (test): {test_err:.4f}")
        print(f"Training time: {train_time:.4f} seconds")
        print(f"Number of iterations: {iterations}")

if __name__ == "__main__":
    main()
