import sqlite3
from datetime import datetime

DB_PATH = "database/cyber_defence_logs.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS email_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            verdict TEXT,
            confidence REAL,
            action TEXT,
            user_override INTEGER
        )
    """)
    conn.commit()
    conn.close()

def log_event(verdict, confidence, action, user_override):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        INSERT INTO email_logs 
        (timestamp, verdict, confidence, action, user_override)
        VALUES (?, ?, ?, ?, ?)
    """, (
        datetime.now().isoformat(),
        verdict,
        confidence,
        action,
        int(user_override)
    ))
    conn.commit()
    conn.close()
