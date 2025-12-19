from xgboost import XGBClassifier

def build_sender_model():
    return XGBClassifier(
        n_estimators=250,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.9,
        colsample_bytree=0.9,
        objective="binary:logistic",
        eval_metric="logloss",
        scale_pos_weight=1,   
        random_state=42,
        n_jobs=-1
    )
