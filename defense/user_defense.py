def generate_user_warning(result):
    verdict = result["verdict"]
    confidence = result["confidence (%)"]
    email_risk = result["email_risk"]
    url_risk = result["url_risk"]
    sender_risk = result["sender_risk"]

    if verdict == "LEGITIMATE":
        return {
            "banner_type": "SAFE",
            "title": "Email appears safe",
            "message": "No phishing indicators were detected.",
            "recommendation": "You can proceed normally."
        }

    reasons = []

    if url_risk >= 0.8:
        reasons.append("Suspicious or malicious link detected")

    if sender_risk >= 0.6:
        reasons.append("Sender email address looks untrustworthy")

    if email_risk >= 0.7:
        reasons.append("Email content matches phishing patterns")

    if confidence >= 85:
        banner_type = "DANGER"
        title = "⚠️ High-Risk Phishing Email"
    else:
        banner_type = "WARNING"
        title = "⚠️ Suspicious Email Detected"

    return {
        "banner_type": banner_type,
        "title": title,
        "confidence": f"{confidence}%",
        "why_this_email_is_dangerous": reasons,
        "recommendation": [
            "Do NOT click on any links",
            "Do NOT download attachments",
            "Do NOT reply to this email",
            "Report this email to your security team"
        ]
    }
