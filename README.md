# Email Automation Tool

A powerful tool that sends personalized emails to contacts from a CSV or Excel file. Customize templates, map any column as a placeholder, and send bulk emails with built-in safety features.

## Features

- **Personalized Emails** — Automatically replaces placeholders with contact data (name, company, etc.)
- **Custom Templates** — Edit the email template to match any use case
- **Email Validation** — Validates email formats and skips invalid addresses
- **Send Confirmation** — Requires manual confirmation before sending
- **Rate Limiting** — Configurable delay between emails to avoid spam filters
- **Detailed Report** — Generates a log of sent/failed emails after completion
- **Multi-File Support** — Process multiple contact files in one run

## How It Works

1. Set up your SMTP credentials in `config.py`
2. Customize the email template in `templates/email_template.txt`
3. Place your contacts file (CSV/Excel) in the `input/` folder
4. Run the tool and type `send` to confirm

## Quick Start

```bash
# Clone the repository
git clone https://github.com/Ahmed-Sewilam86/email-automation-tool.git
cd email-automation-tool

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up configuration
copy config.example.py config.py
# Edit config.py with your SMTP credentials

# Place your contacts file in input/ folder, then run
python main.py
```

## Gmail Setup

To use with Gmail, you need an **App Password** (not your regular password):

1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Enable **2-Step Verification**
3. Go to **App Passwords**
4. Generate a new app password for "Mail"
5. Copy the 16-character password into `config.py`

## Configuration

### SMTP Settings (`config.py`)

```python
SMTP_SETTINGS = {
    "host": "smtp.gmail.com",
    "port": 587,
    "use_tls": True,
    "email": "your_email@gmail.com",
    "password": "your_app_password",
}
```

### Email Template (`templates/email_template.txt`)

Use `{column_name}` placeholders that match your CSV/Excel column headers:

```
Dear {name},

Thank you for choosing {company}. Your {plan} plan is active.

Best regards,
{from_name}
```

### Supported Placeholders

Any column in your CSV/Excel file can be used as a placeholder:

| CSV Column | Placeholder | Example |
|-----------|-------------|---------|
| name      | `{name}`    | John Smith |
| email     | `{email}`   | john@example.com |
| company   | `{company}` | Acme Corp |
| plan      | `{plan}`    | Premium |

## Supported File Types

| Format | Extension |
|--------|-----------|
| CSV    | `.csv`    |
| Excel  | `.xlsx`   |
| Excel (Legacy) | `.xls` |

## Project Structure

```
email-automation-tool/
├── config.py              # SMTP credentials (private - in .gitignore)
├── config.example.py      # Config template (public)
├── api_client.py          # SMTP connection and sending
├── data_processor.py      # Contact loading and email preparation
├── report_generator.py    # Send report generation
├── main.py                # Entry point
├── requirements.txt       # Dependencies
├── templates/             # Email templates
│   └── email_template.txt
└── input/                 # Place contact files here
```

## Tech Stack

- **Python 3.x**
- **Pandas** — Data loading and manipulation
- **smtplib** — SMTP email sending (built-in)
- **OpenPyXL** — Excel file support

## Safety Features

- **Confirmation required** — Must type `send` before any emails are sent
- **Email validation** — Invalid emails are skipped automatically
- **Rate limiting** — Configurable delay between sends (default: 2 seconds)
- **Error handling** — Failed sends are logged, don't stop the process

## EXE Version

A standalone `.exe` version is available — no Python installation required. Just set up your `config.py` and place contacts in the `input/` folder.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.