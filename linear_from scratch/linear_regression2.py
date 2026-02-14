import numpy as np

class LinearRegressionScratch:
    def __init__(self, lr=0.01, epochs=1000):
        self.lr = lr
        self.epochs = epochs
        self.W = None
        self.b = None

    def fit(self, X, y):
        X = np.array(X, dtype=float)
        y = np.array(y, dtype=float)

        n_samples, n_features = X.shape


        self.W = np.zeros(n_features)
        self.b = 0


        for epoch in range(self.epochs):


            y_pred = np.dot(X, self.W) + self.b


            cost = (1 / (2 * n_samples)) * np.sum((y_pred - y) ** 2)


            dW = (1 / n_samples) * np.dot(X.T, (y_pred - y))
            db = (1 / n_samples) * np.sum(y_pred - y)


            self.W -= self.lr * dW
            self.b -= self.lr * db


            if epoch % 100 == 0:
                print(f"Epoch {epoch}, Cost: {cost:.4f}")

    def predict(self, X):
        X = np.array(X, dtype=float)
        return np.dot(X, self.W) + self.b
