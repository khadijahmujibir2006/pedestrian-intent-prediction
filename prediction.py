import pickle

# Load trained model
with open("svm_model.pkl", "rb") as f:
    model = pickle.load(f)

def predict(speed, direction):
    direction_val = 1 if direction == "towards_road" else 0
    
    prob = model.predict_proba([[speed, direction_val]])[0][1]
    
    return prob