
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

from models.combined_model import build_combined_model


DATA_PATH = "data/processed/combined_features.csv"


df = pd.read_csv(DATA_PATH)

X = df[["email_prob", "url_prob", "sender_prob"]]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

model = build_combined_model()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("\nCOMBINED MODEL ACCURACY:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

joblib.dump(model, "artifacts/models/combined_model.pkl")

print("\nCombined AI model saved successfully")
