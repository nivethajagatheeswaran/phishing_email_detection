import re
import pandas as pd

SUSPICIOUS_TLDS = [
    ".xyz", ".top", ".tk", ".ml", ".ga", ".cf", ".gq", ".ru", ".cn"
]

BRAND_KEYWORDS = [
    "paypal", "amazon", "apple", "google",
    "microsoft", "bank", "secure", "update", "verify"
]

FREE_EMAIL_PROVIDERS = [
    "gmail.com", "yahoo.com", "outlook.com", "hotmail.com"
]


def extract_sender_features(sender_input):

    if isinstance(sender_input, str):
        sender_series = pd.Series([sender_input])
    elif isinstance(sender_input, list):
        sender_series = pd.Series(sender_input)
    else:
        sender_series = sender_input.copy()

    sender_series = sender_series.fillna("").str.lower()

    features = []

    for sender in sender_series:

        domain = sender.split("@")[-1] if "@" in sender else ""

        features.append({

            "has_at_symbol": int("@" in sender),
            "sender_length": len(sender),
            "domain_length": len(domain),
            "num_digits": sum(c.isdigit() for c in sender),
            "num_dots": sender.count("."),
            "num_hyphens": sender.count("-"),
            "num_subdomains": domain.count("."),

            "has_suspicious_tld": int(
                any(domain.endswith(tld) for tld in SUSPICIOUS_TLDS)
            ),

            "is_free_email": int(domain in FREE_EMAIL_PROVIDERS),

            "contains_brand_keyword": int(
                any(b in sender for b in BRAND_KEYWORDS)
            ),

            "has_numbers_in_domain": int(any(c.isdigit() for c in domain)),
            "has_mixed_chars": int(
                bool(re.search(r"[a-z].*\d|\d.*[a-z]", domain))
            ),
            "has_double_dots": int(".." in sender),
            "has_ip_like_domain": int(
                bool(re.match(r"\d+\.\d+\.\d+\.\d+", domain))
            ),
        })

    return pd.DataFrame(features)
