import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# === Make sure output folder exists ===
os.makedirs('models', exist_ok=True)

# === Load the CSV file ===
try:
    df = pd.read_csv('data/student_profiles.csv')
except FileNotFoundError:
    print("❌ ERROR: student_profiles.csv not found in the 'data' folder.")
    exit()

# === Check required columns ===
required_cols = ['math_score', 'science_score', 'english_score', 'interest', 'career']
missing = [col for col in required_cols if col not in df.columns]
if missing:
    print(f"❌ ERROR: Missing columns in CSV: {missing}")
    exit()

# === Label Encode categorical columns ===
le_interest = LabelEncoder()
le_career = LabelEncoder()

df['interest_encoded'] = le_interest.fit_transform(df['interest'])
df['career_encoded'] = le_career.fit_transform(df['career'])

# === Feature matrix and label vector ===
X = df[['math_score', 'science_score', 'english_score', 'interest_encoded']]
y = df['career_encoded']

# === Train Random Forest Classifier ===
model = RandomForestClassifier()
model.fit(X, y)

# === Save model and encoders ===
joblib.dump(model, 'models/career_model.pkl')
joblib.dump(le_interest, 'models/le_interest.pkl')
joblib.dump(le_career, 'models/le_career.pkl')

print("✅ Model trained and saved successfully.")
