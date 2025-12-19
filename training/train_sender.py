
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, accuracy_score

from preprocessing.sender_preprocess import extract_sender_features
from models.sender_model import build_sender_model


DATA_PATH = "data/raw/CEAS_08.csv"

df = pd.read_csv(DATA_PATH)
df = df[["sender", "label"]].dropna()

X = extract_sender_features(df["sender"])
y = df["label"]   # 1 = phishing, 0 = legit

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = build_sender_model()
model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)

print("\nSENDER MODEL ACCURACY:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("Class order:", model.classes_)

joblib.dump(model, "artifacts/models/sender_model.pkl")
joblib.dump(scaler, "artifacts/scalers/scaler_sender.pkl")

print("\nSender model + scaler saved successfully")
