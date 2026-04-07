import os

# ─── Website ───────────────────────────────────────────────
URL = "https://www.qatarvisacenter.com/schedule"
LOGIN_URL = "https://www.qatarvisacenter.com/login"

# ─── Monitoring ────────────────────────────────────────────
CHECK_INTERVAL = 20          # seconds between each check
HEADLESS = False             # True = browser hidden

# ─── Email Notification ────────────────────────────────────
EMAIL_SENDER     = os.getenv("EMAIL_SENDER", "gulfjobs300@gmail.com")
EMAIL_PASSWORD   = os.getenv("EMAIL_PASSWORD")
EMAIL_RECIPIENT  = os.getenv("EMAIL_RECIPIENT", "gulfjobs300@gmail.com")

# ─── Telegram Notification ─────────────────────────────────
TELEGRAM_TOKEN   = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# ─── Twilio (Call + WhatsApp) ───────────────────────────────
TWILIO_SID          = os.getenv("TWILIO_SID")
TWILIO_TOKEN        = os.getenv("TWILIO_TOKEN")
TWILIO_PHONE        = os.getenv("TWILIO_PHONE", "+12602394528")
TWILIO_MESSAGING_SID = os.getenv("TWILIO_MESSAGING_SID")
ALERT_PHONE         = os.getenv("ALERT_PHONE", "+923713522729")

# ─── Notification Channels (enable/disable) ────────────────
NOTIFY_EMAIL     = True
NOTIFY_TELEGRAM  = False
NOTIFY_CALL      = True
NOTIFY_WHATSAPP  = True
