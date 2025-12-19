from defense.quarantine import quarantine_email
from pathlib import Path

def run_test():
    email_id = "test123"
    content = "This is a phishing email content"

    path = quarantine_email(email_id, content)
    exists = Path(path).exists()

    print("QUARANTINE FILE CREATED:", "PASS" if exists else "FAIL")
    print("File path:", path)

if __name__ == "__main__":
    run_test()
