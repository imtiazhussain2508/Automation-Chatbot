import logging
import requests
import config

logger = logging.getLogger(__name__)


def send_telegram(user: dict):
    try:
        text = (
            f"🚨 *Visa Slot Available!*\n\n"
            f"👤 Name: {user['name']}\n"
            f"🛂 Passport: {user['passport']}\n\n"
            f"🔗 [Book Now]({config.URL})"
        )
        url = f"https://api.telegram.org/bot{config.TELEGRAM_TOKEN}/sendMessage"
        resp = requests.post(url, json={
            "chat_id": config.TELEGRAM_CHAT_ID,
            "text": text,
            "parse_mode": "Markdown"
        }, timeout=10)
        resp.raise_for_status()
        logger.info("Telegram alert sent.")
        print("[✓] Telegram alert sent.")
    except Exception as e:
        logger.error(f"Telegram error: {e}")
        print(f"[✗] Telegram failed: {e}")
