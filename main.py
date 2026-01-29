# main.py
from models.regression import LinearRegressionModel
from models.classification import KNNModel
from utils.metrics import accuracy_score

# ===== Regression Example =====
reg = LinearRegressionModel()
reg.fit([1, 2, 3], [10, 20, 30])
pred_reg = reg.predict([5, 6])
print(pred_reg)  # [20.0, 20.0]

# ===== Classification Example =====
knn = KNNModel()
knn.train([1, 2, 3], ["A", "A", "B"])
pred_clf = knn.predict([10, 11])
print(pred_clf)  # ['class1', 'class1']

# ===== Accuracy =====
score = accuracy_score(["A", "A"], pred_clf)
print("Accuracy:", score)  # Accuracy: 0.0
