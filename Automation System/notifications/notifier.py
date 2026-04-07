import config
from notifications.email_alert import send_email
from notifications.telegram_alert import send_telegram
from notifications.twilio_alert import send_call, send_whatsapp


def notify(user: dict):
    if config.NOTIFY_EMAIL:
        send_email(user)
    if config.NOTIFY_TELEGRAM:
        send_telegram(user)
    if config.NOTIFY_CALL:
        send_call(user)
    if config.NOTIFY_WHATSAPP:
        send_whatsapp(user)
