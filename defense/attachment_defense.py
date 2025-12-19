import os

DANGEROUS_EXTENSIONS = [
    ".exe", ".scr", ".js", ".vbs", ".bat", ".cmd",
    ".msi", ".ps1", ".jar", ".hta"
]

SUSPICIOUS_EXTENSIONS = [
    ".zip", ".rar", ".7z", ".iso",
    ".pdf", ".docm", ".xlsm", ".pptm", ".html"
]


def attachment_defense_action(
    filename: str,
    attachment_risk: float,
    user_override: bool = False
):
    ext = os.path.splitext(filename.lower())[1]

    if user_override:
        return {
            "action": "ALLOW_OVERRIDE",
            "reason": "User chose to open attachment despite warning"
        }

    if ext in DANGEROUS_EXTENSIONS or attachment_risk >= 0.9:
        return {
            "action": "QUARANTINE",
            "reason": "High-risk attachment type or ML confidence"
        }

    if ext in SUSPICIOUS_EXTENSIONS and attachment_risk >= 0.4:
        return {
            "action": "WARN",
            "reason": "Suspicious attachment with elevated risk"
        }

    return {
        "action": "ALLOW",
        "reason": "Attachment appears safe"
    }
