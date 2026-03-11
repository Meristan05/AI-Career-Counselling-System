import joblib
import numpy as np
import os

# === Load model and encoders from disk ===
def load_model_and_encoders():
    try:
        model = joblib.load('models/career_model.pkl')
        le_interest = joblib.load('models/le_interest.pkl')
        le_career = joblib.load('models/le_career.pkl')
        return model, le_interest, le_career
    except FileNotFoundError:
        print("❌ ERROR: Model or encoders not found. Make sure you have trained the model first.")
        exit()

# === Validate that interest is in training set ===
def validate_interest(interest, le_interest):
    if interest not in le_interest.classes_:
        return False
    return True

# === Preprocess user input into feature vector ===
def create_feature_vector(math, science, english, interest, le_interest):
    try:
        interest_encoded = le_interest.transform([interest])[0]
    except ValueError:
        return None
    return np.array([[math, science, english, interest_encoded]])
