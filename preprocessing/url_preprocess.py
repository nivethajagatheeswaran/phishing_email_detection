import pandas as pd
import tldextract
import re
from urllib.parse import urlparse

def extract_url_features(url):

    parsed = urlparse(url)
    domain = parsed.netloc

    features = {
        "url_length": len(url),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_at": url.count("@"),
        "num_slash": url.count("/"),
        "num_digits": sum(c.isdigit() for c in url),
        "has_https": int(parsed.scheme == "https"),
        "has_ip": int(bool(re.search(r"\b\d{1,3}(\.\d{1,3}){3}\b", domain))),
        "domain_length": len(domain),
        "subdomain_length": len(domain.split(".")[0]) if "." in domain else 0,
        "suspicious_word_count": sum(
            word in url.lower()
            for word in ["secure", "login", "verify", "update", "account"]
        ),
    }

    return features


def preprocess_url_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    feature_dicts = df["url"].apply(extract_url_features)
    return pd.DataFrame(list(feature_dicts))
