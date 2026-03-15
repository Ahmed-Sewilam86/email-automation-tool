"""
Configuration settings for Email Automation Tool.
Copy this file as config.py and fill in your SMTP credentials.
"""

import os
import sys


# === Path Setup (PyInstaller Compatible) ===
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# === Directory Paths ===
INPUT_DIR = os.path.join(BASE_DIR, "input")
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")

# === SMTP Settings ===
SMTP_SETTINGS = {
    "host": "smtp.gmail.com",          # SMTP server (Gmail, Outlook, etc.)
    "port": 587,                        # SMTP port (587 for TLS)
    "use_tls": True,                    # Use TLS encryption
    "email": "your_email@gmail.com",    # Your email address
    "password": "your_app_password",    # App password (NOT your regular password)
}

# === Email Settings ===
EMAIL_SETTINGS = {
    "subject": "Hello {name}!",         # Subject line (supports placeholders)
    "from_name": "Your Company Name",   # Sender display name
    "delay_between_emails": 2,          # Seconds between emails (avoid spam filters)
    "template_file": "email_template.txt",  # Template filename in templates/ folder
}

# === Column Mapping ===
COLUMN_MAPPING = {
    "email_column": "email",            # Column name containing email addresses
    "name_column": "name",              # Column name containing recipient names
}

# === Supported File Types ===
SUPPORTED_EXTENSIONS = [".csv", ".xlsx", ".xls"]