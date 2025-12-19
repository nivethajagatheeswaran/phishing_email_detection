
import shutil
from pathlib import Path
from datetime import datetime

QUARANTINE_DIR = Path("quarantine")

def quarantine_email(email_id, content):
    QUARANTINE_DIR.mkdir(exist_ok=True)

    filename = f"{email_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    filepath = QUARANTINE_DIR / filename

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    return str(filepath)
