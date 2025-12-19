import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import GradientBoostingClassifier  

from preprocessing.url_preprocess import preprocess_url_dataframe

DATA_PATH = "data/raw/new_data_urls.csv"
MODEL_PATH = "artifacts/models/url_model.pkl"
SCALER_PATH = "artifacts/scalers/scaler_url.pkl"

df = pd.read_csv(DATA_PATH)
df = df[["url", "status"]].dropna()

df["status"] = df["status"].map({0: 1, 1: 0})

X = preprocess_url_dataframe(df)
y = df["status"].values

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

model = GradientBoostingClassifier(random_state=42)
model.fit(X_train, y_train)

from sklearn.metrics import classification_report, accuracy_score

y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
print(classification_report(y_test, y_pred))

joblib.dump(model, MODEL_PATH)
joblib.dump(scaler, SCALER_PATH)

print(" URL model and scaler saved successfully.")
