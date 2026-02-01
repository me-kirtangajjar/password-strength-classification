import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

from feature_extraction import extract_features

# Load dataset
data = pd.read_csv("dataset.csv")

# Feature extraction
X = data["password"].apply(extract_features).tolist()
y = data["strength"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "password_model.pkl")

print("Model trained and saved as password_model.pkl")
