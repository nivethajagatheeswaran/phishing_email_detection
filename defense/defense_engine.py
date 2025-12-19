def decide_defense_action(result, user_override=False):

    score = result["confidence (%)"] / 100

    if score >= 0.85:
        if user_override:
            return {
                "action": "ALLOW_OVERRIDE",
                "reason": "User bypassed quarantine",
                "risk_level": "HIGH"
            }
        return {
            "action": "QUARANTINE",
            "reason": "High phishing confidence",
            "risk_level": "HIGH"
        }

    if 0.45 <= score < 0.85:
        return {
            "action": "WARN",
            "reason": "Suspicious email",
            "risk_level": "MEDIUM"
        }

    return {
        "action": "ALLOW",
        "reason": "No threat detected",
        "risk_level": "LOW"
    }
