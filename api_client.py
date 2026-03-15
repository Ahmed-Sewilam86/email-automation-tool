"""
API Client — Handles SMTP connection and email sending.
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from config import SMTP_SETTINGS, EMAIL_SETTINGS


def create_smtp_connection():
    """Create and return an SMTP connection."""
    try:
        server = smtplib.SMTP(SMTP_SETTINGS["host"], SMTP_SETTINGS["port"])

        if SMTP_SETTINGS["use_tls"]:
            server.starttls()

        server.login(SMTP_SETTINGS["email"], SMTP_SETTINGS["password"])
        print(f"  [SMTP] Connected to {SMTP_SETTINGS['host']} successfully")
        return server

    except smtplib.SMTPAuthenticationError:
        print(f"  [ERROR] Authentication failed. Check your email and app password.")
        raise
    except smtplib.SMTPConnectError:
        print(f"  [ERROR] Could not connect to {SMTP_SETTINGS['host']}:{SMTP_SETTINGS['port']}")
        raise
    except Exception as e:
        print(f"  [ERROR] SMTP connection failed: {e}")
        raise


def send_email(server: smtplib.SMTP, email_data: dict) -> bool:
    """Send a single email using the SMTP connection."""
    try:
        msg = MIMEMultipart()
        msg["From"] = f"{EMAIL_SETTINGS['from_name']} <{SMTP_SETTINGS['email']}>"
        msg["To"] = email_data["to"]
        msg["Subject"] = email_data["subject"]

        msg.attach(MIMEText(email_data["body"], "plain"))

        server.sendmail(SMTP_SETTINGS["email"], email_data["to"], msg.as_string())
        return True

    except Exception as e:
        print(f"  [FAILED] Could not send to {email_data['to']}: {e}")
        return False


def close_connection(server: smtplib.SMTP) -> None:
    """Close the SMTP connection."""
    try:
        server.quit()
        print(f"  [SMTP] Connection closed")
    except Exception:
        pass