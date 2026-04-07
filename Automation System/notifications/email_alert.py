import smtplib
import logging
from email.mime.text import MIMEText
import config

logger = logging.getLogger(__name__)


def send_email(user: dict):
    try:
        msg = MIMEText(
            f"Slot available!\n\nName: {user['name']}\nPassport: {user['passport']}\n\nJaldi booking karo: {config.URL}"
        )
        msg["Subject"] = "🚨 Visa Slot Available!"
        msg["From"]    = config.EMAIL_SENDER
        msg["To"]      = config.EMAIL_RECIPIENT

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(config.EMAIL_SENDER, config.EMAIL_PASSWORD)
            server.sendmail(config.EMAIL_SENDER, config.EMAIL_RECIPIENT, msg.as_string())

        logger.info("Email alert sent.")
        print("[✓] Email alert sent.")
    except Exception as e:
        logger.error(f"Email error: {e}")
        print(f"[✗] Email failed: {e}")
