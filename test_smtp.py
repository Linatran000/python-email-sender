
import smtplib
import ssl
from getpass import getpass
from email.message import EmailMessage


SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465


def send_test_email():
    sender = input("Gmail nguoi gui: ").strip()
    password = getpass("Gmail App Password: ").strip().replace(" ", "")
    recipient = input("Email nguoi nhan: ").strip()

    # Tao email
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = "SMTP Test - Python"

    msg.set_content(
        "Xin chao!\n\n"
        "Day la email kiem tra gui qua Gmail SMTP "
        "bang Python smtplib.\n\n"
        "Ket noi va gui email thanh cong!"
    )

    # Tao SSL context
    context = ssl.create_default_context()

    try:
        print("\n[1] Connecting to Gmail SMTP SSL...")

        with smtplib.SMTP_SSL(
            SMTP_SERVER,
            SMTP_PORT,
            context=context,
            timeout=30
        ) as server:

            # Bat debug SMTP
            server.set_debuglevel(1)

            print("[2] TLS connection established.")
            print("[3] Logging in...")

            server.login(sender, password)

            print("[4] Sending email...")
            server.send_message(msg)

        print("\nSUCCESS: Email sent successfully!")

    except smtplib.SMTPAuthenticationError as e:
        print("\nAUTHENTICATION ERROR:", e)

    except smtplib.SMTPServerDisconnected as e:
        print("\nSERVER DISCONNECTED:", e)

    except smtplib.SMTPRecipientsRefused as e:
        print("\nRECIPIENT ERROR:", e)

    except smtplib.SMTPException as e:
        print("\nSMTP ERROR:", e)

    except Exception as e:
        print("\nERROR:", type(e).__name__, e)


if __name__ == "__main__":
    send_test_email()
