import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

# ================= CONFIG =================
SENDER_EMAIL = "vishwasrvibhu@gmail.com"
RECEIVER_EMAIL = "vishwasrvibhu@gmail.com"
RECIPIENT_LIST = ["vishwasrvibhu@gmail.com", "vishwasrchonu@gmail.com"]

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


def send_email(zip_path: Path, receiver_email: str):
    # App password MUST come from env variable
    gmail_app_password = os.getenv("GMAIL_APP_PASSWORD")

    if not gmail_app_password:
        raise RuntimeError("GMAIL_APP_PASSWORD environment variable not set")
    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver_email
    msg["Subject"] = "Automation Test Report - Allure"
    msg.set_content("Please find the attached Allure test reports.")

    with open(zip_path, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="zip",
            filename=zip_path.name,
        )

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SENDER_EMAIL, gmail_app_password)
        server.send_message(msg)
