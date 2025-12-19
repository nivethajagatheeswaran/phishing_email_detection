
def combined_phishing_score(email_risk, url_risk, sender_risk):
    
    #  HARD RULES 
    if url_risk >= 0.90:
        return min(1.0, 0.90 + 0.10 * sender_risk)

    if url_risk >= 0.85 and sender_risk >= 0.60:
        return min(1.0, 0.88 + 0.12 * email_risk)

    # SOFT FUSION 
    score = (
        0.55 * url_risk +
        0.30 * sender_risk +
        0.15 * email_risk
    )

    return score

