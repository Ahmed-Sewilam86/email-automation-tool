"""
Email Automation Tool — Main Entry Point.
Sends personalized emails to contacts from a CSV/Excel file.

Usage:
    1. Set up your SMTP credentials in config.py
    2. Customize the email template in templates/email_template.txt
    3. Place your contacts file in the 'input' folder
    4. Run the tool
"""

import os
import sys
import time

from config import INPUT_DIR, SUPPORTED_EXTENSIONS, EMAIL_SETTINGS
from data_processor import load_contacts, validate_contacts, load_template, prepare_email
from api_client import create_smtp_connection, send_email, close_connection
from report_generator import generate_send_report


def get_input_files() -> list:
    """Get all supported files from the input directory."""
    os.makedirs(INPUT_DIR, exist_ok=True)

    files = [
        f for f in os.listdir(INPUT_DIR)
        if os.path.splitext(f)[1].lower() in SUPPORTED_EXTENSIONS
    ]
    return files


def process_file(filename: str) -> None:
    """Process a single contacts file and send emails."""
    file_path = os.path.join(INPUT_DIR, filename)

    print(f"\n{'='*60}")
    print(f"  Processing: {filename}")
    print(f"{'='*60}")

    # Load and validate contacts
    df = load_contacts(file_path)
    df = validate_contacts(df)

    if len(df) == 0:
        print("  [SKIP] No valid contacts to send to.")
        return

    # Load template
    template = load_template()

    # Confirm before sending
    print(f"\n  Ready to send {len(df)} emails.")
    print(f"  Subject: {EMAIL_SETTINGS['subject']}")
    print(f"  Delay: {EMAIL_SETTINGS['delay_between_emails']}s between emails")
    confirm = input("\n  Type 'send' to confirm, or press Enter to cancel: ")

    if confirm.strip().lower() != "send":
        print("  [CANCELLED] No emails were sent.")
        return

    # Connect to SMTP
    print()
    server = create_smtp_connection()

    # Send emails
    results = []
    for idx in range(len(df)):
        row = df.iloc[idx]
        email_data = prepare_email(template, row)

        success = send_email(server, email_data)
        status = "sent" if success else "failed"

        results.append({
            "name": email_data["name"],
            "email": email_data["to"],
            "status": status,
        })

        status_icon = "SENT" if success else "FAIL"
        print(f"  [{status_icon}] {idx + 1}/{len(df)} — {email_data['name']} ({email_data['to']})")

        # Delay between emails
        if idx < len(df) - 1:
            time.sleep(EMAIL_SETTINGS["delay_between_emails"])

    # Close connection
    close_connection(server)

    # Generate report
    print()
    report = generate_send_report(results, filename)
    print(report)


def main():
    """Main function — process all contact files."""
    print("\n" + "=" * 60)
    print("  EMAIL AUTOMATION TOOL")
    print("  Send Personalized Emails from CSV/Excel")
    print("=" * 60)

    files = get_input_files()

    if not files:
        print(f"\n  No files found in '{INPUT_DIR}'")
        print(f"  Supported formats: {', '.join(SUPPORTED_EXTENSIONS)}")
        print(f"\n  Please add your contacts file and run again.")
        input("\n  Press Enter to exit...")
        sys.exit(0)

    print(f"\n  Found {len(files)} file(s) to process:\n")
    for i, f in enumerate(files, 1):
        print(f"    {i}. {f}")

    for filename in files:
        try:
            process_file(filename)
        except Exception as e:
            print(f"\n  [ERROR] Failed to process {filename}: {e}")

    print(f"\n{'='*60}")
    print(f"  All files processed!")
    print(f"{'='*60}")
    input("\n  Press Enter to exit...")


if __name__ == "__main__":
    main()