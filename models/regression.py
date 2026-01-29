class LinearRegressionModel:
    def fit(self, X, y):
        # simple fake training: average ratio
        self.weight = sum(y) / sum(X)

    def predict(self, X):
        return [self.weight * x for x in X]
