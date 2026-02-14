import numpy as np
class LinearRegression():
    def __init__(self):
        self.m = None
        self.c = None

    def fit(self, X, Y):
        x = X.flatten()
        y = Y.flatten()

        x_mean = np.mean(x)
        y_mean = np.mean(y)

        numerator = np.sum((x - x_mean) * (y - y_mean))
        denominator = np.sum((x - x_mean) **2)

        self.m = numerator/denominator
        self.c = y_mean - self.m * x_mean

    def predict(self, X):
        x = np.array(X).flatten()
        return self.m*x + self.c


