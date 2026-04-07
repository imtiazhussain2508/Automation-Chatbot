import logging
from twilio.rest import Client
import config

logger = logging.getLogger(__name__)


def _client():
    return Client(config.TWILIO_SID, config.TWILIO_TOKEN)


def send_sms(user: dict):
    """Send SMS via Twilio Messaging Service."""
    try:
        msg = _client().messages.create(
            body=(
                f"VISA SLOT AVAILABLE!\n"
                f"Name: {user['name']}\n"
                f"Passport: {user['passport']}\n"
                f"Book NOW: https://www.qatarvisacenter.com/schedule"
            ),
            messaging_service_sid=config.TWILIO_MESSAGING_SID,
            to=config.ALERT_PHONE
        )
        logger.info(f"SMS sent: {msg.sid}")
        print(f"[✓] SMS sent to {config.ALERT_PHONE}")
    except Exception as e:
        logger.error(f"SMS error: {e}")
        print(f"[✗] SMS failed: {e}")


def send_call(user: dict):
    """Direct phone call with voice alert."""
    try:
        call = _client().calls.create(
            twiml=(
                f"<Response>"
                f"<Say>Alert! Visa slot is now available for {user['name']}. Please book immediately on Qatar Visa Center website.</Say>"
                f"<Pause length='1'/>"
                f"<Say>Book now before slot is gone!</Say>"
                f"</Response>"
            ),
            to=config.ALERT_PHONE,
            from_=config.TWILIO_PHONE
        )
        logger.info(f"Call placed: {call.sid}")
        print(f"[✓] Call placed to {config.ALERT_PHONE}")
    except Exception as e:
        logger.error(f"Call error: {e}")
        print(f"[✗] Call failed: {e}")


def send_whatsapp(user: dict):
    """WhatsApp message via Twilio Sandbox."""
    try:
        msg = _client().messages.create(
            body=(
                f"🚨 *VISA SLOT AVAILABLE!*\n\n"
                f"👤 Name: {user['name']}\n"
                f"🛂 Passport: {user['passport']}\n"
                f"📋 Visa: {user['visa']}\n\n"
                f"🔗 Book NOW: https://www.qatarvisacenter.com/schedule"
            ),
            from_=f"whatsapp:{config.TWILIO_PHONE}",
            to=f"whatsapp:{config.ALERT_PHONE}"
        )
        logger.info(f"WhatsApp sent: {msg.sid}")
        print(f"[✓] WhatsApp sent to {config.ALERT_PHONE}")
    except Exception as e:
        logger.error(f"WhatsApp error: {e}")
        print(f"[✗] WhatsApp failed: {e}")
