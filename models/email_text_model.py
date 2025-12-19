from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline, FeatureUnion
import joblib


def build_email_text_model():

    word_tfidf = TfidfVectorizer(
        max_features=25000,
        ngram_range=(1, 3),
        min_df=2,
        max_df=0.95,
        sublinear_tf=True,
        strip_accents="unicode"
    )

    char_tfidf = TfidfVectorizer(
        analyzer="char",
        ngram_range=(3, 5),  
        min_df=3,
        sublinear_tf=True
    )

    pipeline = Pipeline([
        ("features", FeatureUnion([
            ("word_tfidf", word_tfidf),
            ("char_tfidf", char_tfidf),
        ])),
        ("clf", LogisticRegression(
            max_iter=3000,
            class_weight="balanced",
            n_jobs=-1
        ))
    ])

    return pipeline


def save_model(model, path: str):
    joblib.dump(model, path)


def load_model(path: str):
    return joblib.load(path)
