import numpy as np
from sklearn.svm import SVC
import pickle

# Example training data (you can improve later)
# [speed, direction]
X = [
    [5, 1], [6, 1], [7, 1],   # crossing
    [0, 0], [1, 0], [2, 0]    # not crossing
]

y = [1, 1, 1, 0, 0, 0]  # 1 = cross, 0 = not cross

model = SVC(probability=True)
model.fit(X, y)

# Save model
with open("svm_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved")