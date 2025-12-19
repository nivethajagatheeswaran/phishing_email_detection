import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import numpy as np
from preprocessing.text_preprocess import clean_email_text
from models.email_text_model import build_email_text_model, save_model


DATA_PATH = "data/raw/CEAS_08.csv"
MODEL_PATH = "artifacts/models/email_text_model.pkl"


def load_data(path):
    df = pd.read_csv(path)

    text_col = "body"
    label_col = "label"

    df = df[[text_col, label_col]].dropna()
    df[text_col] = df[text_col].apply(clean_email_text)

    return df[text_col], df[label_col]


def train():
    X, y = load_data(DATA_PATH)
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        stratify=y,
        random_state=42
    )

    model = build_email_text_model()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print("\nAccuracy:", accuracy_score(y_test, y_pred))
    print("\nClassification Report:\n", classification_report(y_test, y_pred))

    save_model(model, MODEL_PATH)
    print(f"\nModel saved to {MODEL_PATH}")


if __name__ == "__main__":
    train()
