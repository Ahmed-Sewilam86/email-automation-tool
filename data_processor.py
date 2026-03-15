"""
Data Processor — Loads contact data and prepares personalized emails.
"""

import os
import re

import pandas as pd

from config import INPUT_DIR, TEMPLATES_DIR, COLUMN_MAPPING, EMAIL_SETTINGS


def load_contacts(file_path: str) -> pd.DataFrame:
    """Load contacts from a CSV or Excel file."""
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
    elif file_path.endswith((".xlsx", ".xls")):
        df = pd.read_excel(file_path)
    else:
        raise ValueError(f"Unsupported file type: {file_path}")

    print(f"  [LOADED] {len(df)} contacts from {os.path.basename(file_path)}")
    return df


def validate_contacts(df: pd.DataFrame) -> pd.DataFrame:
    """Validate contacts: check required columns and email format."""
    email_col = COLUMN_MAPPING["email_column"]
    name_col = COLUMN_MAPPING["name_column"]

    # Check required columns exist
    if email_col not in df.columns:
        raise ValueError(f"Email column '{email_col}' not found. Available: {list(df.columns)}")
    if name_col not in df.columns:
        raise ValueError(f"Name column '{name_col}' not found. Available: {list(df.columns)}")

    # Remove rows with missing email
    before = len(df)
    df = df.dropna(subset=[email_col]).reset_index(drop=True)
    removed = before - len(df)
    if removed > 0:
        print(f"  [SKIPPED] {removed} contacts with missing email")

    # Validate email format
    email_pattern = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    valid_mask = df[email_col].apply(lambda x: bool(email_pattern.match(str(x).strip())))

    invalid_count = (~valid_mask).sum()
    if invalid_count > 0:
        invalid_emails = df.loc[~valid_mask, email_col].tolist()
        print(f"  [WARNING] {invalid_count} invalid emails found: {invalid_emails}")

    df = df[valid_mask].reset_index(drop=True)
    print(f"  [VALID] {len(df)} contacts ready to send")
    return df


def load_template() -> str:
    """Load the email template from the templates directory."""
    template_file = EMAIL_SETTINGS["template_file"]
    template_path = os.path.join(TEMPLATES_DIR, template_file)

    if not os.path.exists(template_path):
        raise FileNotFoundError(f"Template not found: {template_path}")

    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    print(f"  [TEMPLATE] Loaded: {template_file}")
    return template


def prepare_email(template: str, row: pd.Series) -> dict:
    """Prepare a personalized email for one contact."""
    email_col = COLUMN_MAPPING["email_column"]
    name_col = COLUMN_MAPPING["name_column"]

    recipient_email = str(row[email_col]).strip()
    recipient_name = str(row[name_col]).strip()

    # Build placeholders from all columns
    placeholders = {col: str(row[col]) for col in row.index}
    placeholders["from_name"] = EMAIL_SETTINGS["from_name"]

    # Replace placeholders in subject
    subject = EMAIL_SETTINGS["subject"]
    for key, value in placeholders.items():
        subject = subject.replace(f"{{{key}}}", value)

    # Replace placeholders in body
    body = template
    for key, value in placeholders.items():
        body = body.replace(f"{{{key}}}", value)

    return {
        "to": recipient_email,
        "name": recipient_name,
        "subject": subject,
        "body": body,
    }