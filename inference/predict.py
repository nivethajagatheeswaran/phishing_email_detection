import joblib
import pandas as pd
from pathlib import Path

from preprocessing.text_preprocess import clean_email_text
from preprocessing.url_preprocess import extract_url_features
from preprocessing.sender_preprocess import extract_sender_features


BASE_DIR = Path("C:/Users/NIVETHA/Ai_based_cyber_system/phishing_email_detection")

EMAIL_MODEL_PATH = BASE_DIR / "artifacts/models/email_text_model.pkl"
URL_MODEL_PATH = BASE_DIR / "artifacts/models/url_model.pkl"
SENDER_MODEL_PATH = BASE_DIR / "artifacts/models/sender_model.pkl"

URL_SCALER_PATH = BASE_DIR / "artifacts/scalers/scaler_url.pkl"
SENDER_SCALER_PATH = BASE_DIR / "artifacts/scalers/scaler_sender.pkl"



email_model = joblib.load(EMAIL_MODEL_PATH)
url_model = joblib.load(URL_MODEL_PATH)
sender_model = joblib.load(SENDER_MODEL_PATH)

url_scaler = joblib.load(URL_SCALER_PATH)
sender_scaler = joblib.load(SENDER_SCALER_PATH)


TRUSTED_DOMAINS = [
    "google.com",
    "accounts.google.com",
    "paypal.com",
    "amazon.com",
    "microsoft.com"
]


def is_trusted_url(url: str):
    if not url:
        return False
    url = url.lower()
    return any(td in url for td in TRUSTED_DOMAINS)


def combined_phishing_score(email_risk, url_risk, sender_risk, url=None):

    if is_trusted_url(url) and sender_risk < 0.3 and email_risk < 0.4:
        return 0.05

    if url_risk >= 0.9:
        return max(0.9, 0.7 * url_risk + 0.2 * email_risk + 0.1 * sender_risk)

    if email_risk >= 0.7 and sender_risk >= 0.5:
        return max(0.85, 0.5 * email_risk + 0.3 * url_risk + 0.2 * sender_risk)

    if url_risk == 0 and email_risk >= 0.75 and sender_risk >= 0.6:
        return 0.9

    return (
        0.45 * email_risk +
        0.35 * url_risk +
        0.20 * sender_risk
    )


def predict_phishing(subject, body, urls, sender, mode="user"):
    
    if mode == "soc":
        threshold = 0.30   # SOC mode
    else:
        threshold = 0.60   # User mode

    email_text = clean_email_text(subject + " " + body)
    email_risk = email_model.predict_proba([email_text])[0][1]

    if urls:
        url_features = extract_url_features(urls)
        url_df = pd.DataFrame([url_features])

        url_df = url_df.reindex(
            columns=url_scaler.feature_names_in_,
            fill_value=0
        )

        url_scaled = url_scaler.transform(url_df)
        url_scaled_df = pd.DataFrame(
            url_scaled,
            columns=url_scaler.feature_names_in_
        )

        url_risk = url_model.predict_proba(url_scaled_df)[0][1]
    else:
        url_risk = 0.0

    sender_df = extract_sender_features(sender)
    sender_df = sender_df.reindex(
        columns=sender_scaler.feature_names_in_,
        fill_value=0
    )

    sender_scaled = sender_scaler.transform(sender_df)
    sender_scaled_df = pd.DataFrame(
        sender_scaled,
        columns=sender_scaler.feature_names_in_
    )

    sender_risk = sender_model.predict_proba(sender_scaled_df)[0][1]

    final_score = combined_phishing_score(
        email_risk, url_risk, sender_risk, urls
    )

    verdict = "PHISHING" if final_score >= threshold else "LEGITIMATE"

    return {
        "verdict": verdict,
        "confidence (%)": round(final_score * 100, 2),
        "email_risk": round(email_risk, 3),
        "url_risk": round(url_risk, 3),
        "sender_risk": round(sender_risk, 3),
        "mode": mode,
        "threshold_used": threshold
    }
