class KNNModel:
    def train(self, X, y):
        self.X = X
        self.y = y

    def predict(self, X_test):
        # fake prediction (for demo only)
        return ["class1" for _ in X_test]
