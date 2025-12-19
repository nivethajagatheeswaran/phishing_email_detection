import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()


def clean_email_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\s+", " ", text)

    tokens = text.split()
    tokens = [
        lemmatizer.lemmatize(t)
        for t in tokens
        if t not in stop_words
    ]

    return " ".join(tokens)
