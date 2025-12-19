import customtkinter as ctk
from tkinter import messagebox
from pathlib import Path
import joblib
import pandas as pd

from preprocessing.text_preprocess import clean_email_text
from preprocessing.url_preprocess import extract_url_features
from preprocessing.sender_preprocess import extract_sender_features
from inference.secure_predict import predict_phishing 

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BASE_DIR = Path("C:/Users/NIVETHA/Ai_based_cyber_system/phishing_email_detection")

emails = [
    {
        "sender": "support@accounts.google.com",
        "subject": "Security Alert",
        "body": "We detected a new login to your account.",
        "urls": "https://accounts.google.com"
    },
    {
        "sender": "paypal@secure-login.ru",
        "subject": "Verify your PayPal account",
        "body": "Click the link below to restore access.",
        "urls": "http://paypal-secure-login.verify-user.ru/update"
    },
    {
        "sender": "admin@unknown.xyz",
        "subject": "Urgent Action Required",
        "body": "Your account will be suspended today.",
        "urls": ""
    }

]



quarantine = []

def risk_color(score):
    if score >= 0.85:
        return "#ff4d4d"
    elif score >= 0.6:
        return "#ffaa00"
    return "#44dd88"

def risk_level(score):
    if score >= 0.85:
        return "QUARANTINE"
    elif score >= 0.6:
        return "WARNING"
    return "ALLOW"

def open_email():
    messagebox.showinfo(
        "Email Opened",
        "Email opened by user decision."
    )

def quarantine_email(email):
    quarantine.append(email)

    btn = ctk.CTkButton(
        quarantine_list,
        text=email["subject"],
        fg_color="#2b2b2b",
        hover_color="#3a3a3a",
        command=lambda e=email: show_quarantine_info(e)
    )
    btn.pack(fill="x", pady=4)

    messagebox.showwarning(
        "Quarantined",
        "Email moved to quarantine.\nIt cannot be opened unless restored."
    )

def show_quarantine_info(email):
    content.delete("1.0", "end")
    content.insert(
        "end",
        "⚠️ THIS EMAIL IS QUARANTINED ⚠️\n\n"
        f"From: {email['sender']}\n"
        f"Subject: {email['subject']}\n\n"
        f"{email['body']}\n\n"
        "Reason: High phishing risk detected.\n"
        "Action required: User review only."
    )

    risk_label.configure(
        text="QUARANTINED — ACCESS RESTRICTED",
        text_color="#ff4d4d"
    )

    for widget in action_frame.winfo_children():
        widget.destroy()

app = ctk.CTk()
app.geometry("1000x600")
app.title("AI Phishing Defense Inbox")

# LEFT PANEL
left_frame = ctk.CTkFrame(app, width=300)
left_frame.pack(side="left", fill="y", padx=10, pady=10)

email_list = ctk.CTkScrollableFrame(left_frame)
email_list.pack(fill="both", expand=True)

ctk.CTkLabel(
    left_frame,
    text="🛑 Quarantine",
    font=("Arial", 16, "bold"),
    text_color="#ff4d4d"
).pack(pady=(20, 5))

quarantine_list = ctk.CTkScrollableFrame(left_frame, height=150)
quarantine_list.pack(fill="x", padx=5)

# RIGHT PANEL
right_frame = ctk.CTkFrame(app)
right_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

content = ctk.CTkTextbox(right_frame, height=200)
content.pack(fill="x", padx=10, pady=10)

risk_label = ctk.CTkLabel(
    right_frame,
    text="Select an email",
    font=("Arial", 18, "bold")
)
risk_label.pack(pady=10)

bars_frame = ctk.CTkFrame(right_frame)
bars_frame.pack(fill="x", padx=20)

email_risk_bar = ctk.CTkProgressBar(bars_frame)
url_risk_bar = ctk.CTkProgressBar(bars_frame)
sender_risk_bar = ctk.CTkProgressBar(bars_frame)

for label, bar in [
    ("Email Risk", email_risk_bar),
    ("URL Risk", url_risk_bar),
    ("Sender Risk", sender_risk_bar)
]:
    ctk.CTkLabel(bars_frame, text=label).pack(anchor="w")
    bar.pack(fill="x", pady=5)

action_frame = ctk.CTkFrame(right_frame)
action_frame.pack(pady=20)

def display_email(email):
    content.delete("1.0", "end")
    content.insert(
        "end",
        f"From: {email['sender']}\n\n"
        f"Subject: {email['subject']}\n\n"
        f"{email['body']}"
    )

    result = predict_phishing(
        email["subject"],
        email["body"],
        email["urls"],
        email["sender"]
    )

    final_score = result["confidence (%)"] / 100
    level = risk_level(final_score)

    email_risk_bar.set(result["email_risk"])
    url_risk_bar.set(result["url_risk"])
    sender_risk_bar.set(result["sender_risk"])

    risk_label.configure(
        text=f"{level} — {result['verdict']} ({result['confidence (%)']}%)",
        text_color=risk_color(final_score)
    )

    for widget in action_frame.winfo_children():
        widget.destroy()

    if level == "ALLOW":
        ctk.CTkButton(
            action_frame,
            text="✅ Open",
            fg_color="#44dd88",
            command=open_email
        ).pack(padx=10)

    elif level == "WARNING":
        ctk.CTkButton(
            action_frame,
            text="⚠️ Open Anyway",
            fg_color="#ffaa00",
            command=open_email
        ).pack(padx=10)

    elif level == "QUARANTINE":
        ctk.CTkButton(
            action_frame,
            text="🛑 Quarantine",
            fg_color="#ff4d4d",
            command=lambda: quarantine_email(email)
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            action_frame,
            text="⚠️ Open Anyway",
            fg_color="#ffaa00",
            command=open_email
        ).pack(side="left", padx=10)

for email in emails:
    btn = ctk.CTkButton(
        email_list,
        text=email["subject"],
        anchor="w",
        command=lambda e=email: display_email(e)
    )
    btn.pack(fill="x", pady=5)

app.mainloop()
