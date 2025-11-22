# train_models.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
import joblib
import os
from utils import extract_features

# Load dataset
df = pd.read_csv("data/steps_dataset.csv")

# Extract features
features = []
for _, row in df.iterrows():
    arr = eval(row["array"])
    feat = extract_features(arr)
    features.append([feat["n"], feat["sortedness"], feat["dup_frac"], feat["val_range"]])

X = pd.DataFrame(features, columns=["n", "sortedness", "dup_frac", "val_range"])
y_algo = df["algorithm"]
y_steps = df["total_ops"]

# Split
X_train_a, X_test_a, y_train_a, y_test_a = train_test_split(X, y_algo, test_size=0.2, random_state=42)
X_train_s, X_test_s, y_train_s, y_test_s = train_test_split(X, y_steps, test_size=0.2, random_state=42)

# Train models
algo_model = RandomForestClassifier()
algo_model.fit(X_train_a, y_train_a)
print("Algorithm model trained. Test accuracy:", algo_model.score(X_test_a, y_test_a))

steps_model = RandomForestRegressor()
steps_model.fit(X_train_s, y_train_s)
print("Steps model trained. Test R2:", steps_model.score(X_test_s, y_test_s))

# Save models
os.makedirs("models", exist_ok=True)
joblib.dump(algo_model, "models/algo_model.pkl")
joblib.dump(steps_model, "models/steps_model.pkl")
print("Models saved: models/algo_model.pkl, models/steps_model.pkl")

