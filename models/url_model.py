import joblib
import xgboost as xgb
from sklearn.calibration import CalibratedClassifierCV


def build_url_model():

    base_model = xgb.XGBClassifier(
        n_estimators=400,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.9,
        colsample_bytree=0.9,
        objective="binary:logistic",
        eval_metric="logloss",
        n_jobs=-1,
        random_state=42
    )

    calibrated_model = CalibratedClassifierCV(
        base_model,
        method="isotonic",
        cv=3
    )

    return calibrated_model


def save_model(model, path: str):
    joblib.dump(model, path)


def load_model(path: str):
    return joblib.load(path)
