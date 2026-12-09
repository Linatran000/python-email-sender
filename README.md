# Python Email Sender

A Python project demonstrating email transmission through Gmail SMTP.

## Features

- Send emails using Python `smtplib`.
- Establish a secure SMTP connection using SSL/TLS.
- Authenticate with Gmail.
- Provide a graphical email interface using Tkinter.
- Support email attachments (GUI version).

## Requirements

- Python 3
- Gmail account
- Gmail App Password

## Project Structure

```text
python-email-sender/
├── README.md
├── send_email.py
└── email_gui.py
```

## How to Run

### 1. Basic Email Sender

```bash
py send_email.py
```

### 2. GUI Email Sender

```bash
py email_gui.py
```

## SMTP Configuration

| Parameter | Value |
|---|---|
| SMTP Server | smtp.gmail.com |
| Port | 465 |
| Protocol | SMTP over SSL/TLS |
| Authentication | Gmail App Password |

## Notes

- Enable 2-Step Verification on your Google account.
- Generate an App Password for SMTP authentication.
- Do not upload passwords or other credentials to GitHub.

## Technologies

- Python
- smtplib
- ssl
- Tkinter
- Gmail SMTP
