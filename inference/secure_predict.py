from inference.predict import predict_phishing
from defense.defense_engine import decide_defense_action
from defense.audit_logger import init_db, log_event
from defense.quarantine import quarantine_email

init_db()

def secure_email_check(
    email_id,
    subject,
    body,
    urls,
    sender,
    user_override=False
):
    result = predict_phishing(subject, body, urls, sender)

    decision = decide_defense_action(result, user_override)

    if decision["action"] == "QUARANTINE":
        quarantine_email(email_id, subject + "\n\n" + body)

    log_event(
        result["verdict"],
        result["confidence (%)"],
        decision["action"],
        user_override
    )

    return {
        **result,
        **decision
    }
