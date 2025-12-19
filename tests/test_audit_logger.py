from defense.audit_logger import init_db, log_event
import sqlite3

DB_PATH = "database/cyber_defence_logs.db"

def run_test():
    init_db()
    log_event("PHISHING", 92.5, "QUARANTINE", False)

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT verdict, action FROM email_logs ORDER BY id DESC LIMIT 1")
    row = c.fetchone()
    conn.close()

    if row:
        print("LOG ENTRY FOUND:", row, "PASS")
    else:
        print("LOG ENTRY MISSING  FAIL")

if __name__ == "__main__":
    run_test()
