from urllib.parse import urlparse


def get_domain(url):
    try:
        return urlparse(url).netloc
    except Exception:
        return "unknown"


def url_defense_action(url, url_risk, user_override=False):
    domain = get_domain(url)

    if user_override:
        return {
            "url": url,
            "domain": domain,
            "action": "ALLOW_OVERRIDE",
            "severity": "USER_OVERRIDE",
            "message": "User chose to proceed despite security warning.",
            "user_instruction": [
                "Proceed with caution",
                "Do not enter sensitive information"
            ]
        }

    if url_risk >= 0.7:
        return {
            "url": url,
            "domain": domain,
            "action": "QUARANTINE",
            "severity": "HIGH",
            "message": "This link is quarantined due to high phishing risk.",
            "user_instruction": [
                "This link is disabled by default",
                "Click 'Proceed Anyway' to open at your own risk",
                "Recommended: Delete this email"
            ],
            "allow_override": True
        }

    if url_risk >= 0.3:
        return {
            "url": url,
            "domain": domain,
            "action": "WARN",
            "severity": "MEDIUM",
            "message": "This link looks suspicious.",
            "user_instruction": [
                "Verify the sender before clicking",
                "Check domain spelling carefully"
            ],
            "allow_override": True
        }

    return {
        "url": url,
        "domain": domain,
        "action": "ALLOW",
        "severity": "LOW",
        "message": "No immediate threat detected.",
        "user_instruction": [
            "You may proceed normally"
        ],
        "allow_override": False
    }
