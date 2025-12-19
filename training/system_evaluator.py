import pandas as pd
import joblib
from pathlib import Path
from preprocessing.text_preprocess import clean_email_text
from preprocessing.url_preprocess import extract_url_features
from preprocessing.sender_preprocess import extract_sender_features
from models.combined_model import combined_phishing_score
from sklearn.metrics import classification_report, accuracy_score

BASE_DIR = Path("C:/Users/NIVETHA/Ai_based_cyber_system/phishing_email_detection")

email_model = joblib.load(BASE_DIR / "artifacts/models/email_text_model.pkl")
url_model = joblib.load(BASE_DIR / "artifacts/models/url_model.pkl")
sender_model = joblib.load(BASE_DIR / "artifacts/models/sender_model.pkl")

url_scaler = joblib.load(BASE_DIR / "artifacts/scalers/scaler_url.pkl")
sender_scaler = joblib.load(BASE_DIR / "artifacts/scalers/scaler_sender.pkl")

DATA_PATH = BASE_DIR / "data/raw/CEAS_08.csv" 
df = pd.read_csv(DATA_PATH)
df.dropna(inplace=True)
X_email_text = (df["subject"] + " " + df["body"]).apply(clean_email_text)
X_url_raw = df["urls"]
X_sender_raw = df["sender"]
y_true = df["label"].values

def system_predict(email_text, url_raw, sender_raw, threshold=0.6):

    email_prob = email_model.predict_proba([email_text])[0][1]

    if url_raw:
        url_str = str(url_raw)  
        if url_str == "0" or url_str.lower() == "nan":
            url_prob = 0.0  
        else:
            url_feat = extract_url_features(url_str)
            url_df = pd.DataFrame([url_feat])
            url_scaled = url_scaler.transform(url_df)
            url_prob = url_model.predict_proba(url_scaled)[0][1]
    else:
        url_prob = 0.0   

    sender_feat = extract_sender_features(sender_raw)
    if not isinstance(sender_feat, pd.DataFrame):
        sender_feat = pd.DataFrame(sender_feat)

    sender_feat = sender_feat.reindex(
        columns=sender_scaler.feature_names_in_,
        fill_value=0
    )
    sender_scaled = sender_scaler.transform(sender_feat)
    sender_prob = sender_model.predict_proba(sender_scaled)[0][1]

    final_score = combined_phishing_score(email_prob, url_prob, sender_prob)

    verdict = 1 if final_score >= threshold else 0  # 1 - PHISHING  0 - LEGIT
    return verdict, email_prob, url_prob, sender_prob, final_score

thresholds = [i/100 for i in range(30, 81, 5)]  
results = []

for th in thresholds:
    y_pred = []
    for e, u, s in zip(X_email_text, X_url_raw, X_sender_raw):
        pred, *_ = system_predict(e, u, s, threshold=th)
        y_pred.append(pred)

    acc = accuracy_score(y_true, y_pred)
    report = classification_report(y_true, y_pred, output_dict=True)
    phishing_recall = report['1']['recall']  
    results.append({
        "threshold": th,
        "accuracy": acc,
        "phishing_recall": phishing_recall
    })
    print(f"Threshold={th:.2f} | Accuracy={acc:.4f} | Phishing Recall={phishing_recall:.4f}")

best = max(results, key=lambda x: x["phishing_recall"])
print("\nBest Threshold for PHISHING detection:", best)
