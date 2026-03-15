"""
Report Generator — Generates a log report of sent emails.
"""

import os
from datetime import datetime

from config import INPUT_DIR


def generate_send_report(results: list, original_filename: str) -> str:
    """Generate a summary report of the email sending operation."""
    total = len(results)
    sent = sum(1 for r in results if r["status"] == "sent")
    failed = sum(1 for r in results if r["status"] == "failed")

    report_lines = [
        "=" * 60,
        "  EMAIL SENDING REPORT",
        "=" * 60,
        "",
        f"  Date           : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"  Source File     : {original_filename}",
        f"  Total Contacts  : {total}",
        f"  Sent            : {sent}",
        f"  Failed          : {failed}",
        "",
        "-" * 60,
        "  DETAILS",
        "-" * 60,
        "",
    ]

    for i, result in enumerate(results, 1):
        status_icon = "OK" if result["status"] == "sent" else "FAIL"
        report_lines.append(
            f"  {i:3}. [{status_icon}] {result['name']:<25} {result['email']}"
        )

    report_lines.extend([
        "",
        "=" * 60,
        f"  {sent}/{total} emails sent successfully!",
        "=" * 60,
    ])

    report_text = "\n".join(report_lines)

    # Save report
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_filename = f"send_report_{timestamp}.txt"
    report_path = os.path.join(INPUT_DIR, "..", report_filename)
    report_path = os.path.normpath(report_path)

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_text)

    print(f"  [SAVED] Report: {report_path}")
    return report_text