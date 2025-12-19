import pandas as pd
from sklearn.metrics import classification_report, accuracy_score
from inference.predict import predict_phishing

DATA_PATH = "data/raw/CEAS_08.csv"

df = pd.read_csv(DATA_PATH)
df = df[["subject", "body", "sender", "label"]].dropna()

y_true = []
y_pred = []

print("Running full system evaluation...")

for _, row in df.iterrows():
    result = predict_phishing(
        subject=row["subject"],
        body=row["body"],
        urls="",                  
        sender=row["sender"]
    )

    predicted_label = 1 if result["verdict"] == "PHISHING" else 0

    y_true.append(row["label"])
    y_pred.append(predicted_label)

print("\nSYSTEM ACCURACY:", accuracy_score(y_true, y_pred))
print("\nSYSTEM CLASSIFICATION REPORT:\n")
print(classification_report(y_true, y_pred))
