# 🛂 QVC Slot Monitor — Qatar Visa Center Automation

An intelligent automation system for monitoring visa appointment slots at the Qatar Visa Center and automating the booking process with multi-channel notifications.

## 📋 Overview

This project automates the tedious process of checking appointment slot availability and booking visa interviews at the Qatar Visa Center. It monitors the official website, alerts users through multiple channels when slots are available, and can automatically fill and submit application forms.

**Key Features:**
- ✅ Real-time slot availability monitoring
- ✅ Automated form filling
- ✅ Multi-channel notifications (Email, Telegram, Twilio Call/WhatsApp)
- ✅ GUI and CLI interfaces
- ✅ User profile management
- ✅ Activity logging and tracking
- ✅ Headless browser support

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Google Chrome or Chromium browser

### Installation

1. **Clone or download the project:**
```bash
cd "Automation System"
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

### Configuration

Edit `config.py` to set your preferences, and keep all secrets in environment variables instead of hardcoding them.

```python
import os

# Website configuration
URL = "https://www.qatarvisacenter.com/schedule"

# Monitoring settings
CHECK_INTERVAL = 20          # Check every 20 seconds
HEADLESS = False             # Set True to hide browser

# Email alerts
EMAIL_SENDER = os.getenv("EMAIL_SENDER", "your-email@gmail.com")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_RECIPIENT = os.getenv("EMAIL_RECIPIENT", "recipient@example.com")

# Telegram alerts
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Twilio (WhatsApp & Call alerts)
TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_TOKEN = os.getenv("TWILIO_TOKEN")
TWILIO_PHONE = os.getenv("TWILIO_PHONE", "your-twilio-number")
TWILIO_MESSAGING_SID = os.getenv("TWILIO_MESSAGING_SID")
ALERT_PHONE = os.getenv("ALERT_PHONE", "+923713522729")

# Enable/disable notification channels
NOTIFY_EMAIL = True
NOTIFY_TELEGRAM = False
NOTIFY_CALL = True
NOTIFY_WHATSAPP = True
```

> **Important:** Do not commit actual API keys, tokens, or passwords to GitHub. Set them in your deployment environment or server dashboard instead.

---

## 📁 Project Structure

```
Automation System/
├── app.py                    # GUI interface (Tkinter)
├── main.py                   # CLI interface
├── config.py                 # Configuration settings
├── notifier.py              # Notification orchestrator
├── requirements.txt         # Python dependencies
│
├── core/
│   ├── __init__.py
│   ├── browser.py          # Selenium WebDriver setup
│   ├── monitor.py          # Slot availability detection
│   └── form_filler.py      # Automated form filling
│
├── notifications/
│   ├── __init__.py
│   ├── notifier.py         # Notification dispatcher
│   ├── email_alert.py      # Email notifications
│   ├── telegram_alert.py   # Telegram bot notifications
│   └── twilio_alert.py     # Twilio calls & WhatsApp
│
├── users/
│   └── users.json          # User profiles (name, passport, visa, phone, email)
│
├── logs/
│   └── activity.log        # System activity log
│
└── README.md               # This file
```

---

## 🎯 Usage

### Option 1: GUI Interface (Recommended for beginners)

```bash
python app.py
```

**Features:**
- Visual status display
- User profile selection/creation
- Real-time activity log
- Start/stop controls
- Notification settings

### Option 2: CLI Interface (Terminal based)

```bash
python main.py
```

**Features:**
- Quick start with existing user profiles
- Manual CAPTCHA/OTP handling prompts
- Minimal resource usage
- Ideal for server deployment

---

## 👤 User Management

### Adding Users

Edit `users/users.json`:

```json
[
  {
    "id": "user1",
    "name": "Ahmed Ali",
    "passport": "AP12345678",
    "visa": "V123456",
    "phone": "+923001234567",
    "email": "ahmed@example.com",
    "active": true
  },
  {
    "id": "user2",
    "name": "Fatima Khan",
    "passport": "AP98765432",
    "visa": "V654321",
    "phone": "+923009876543",
    "email": "fatima@example.com",
    "active": false
  }
]
```

**Fields:**
- `id`: Unique identifier
- `name`: Full name
- `passport`: Passport number
- `visa`: Visa application number
- `phone`: Contact phone
- `email`: Email address
- `active`: Enable/disable user

---

## 🔧 Core Components

### Browser Module (`core/browser.py`)
- Initializes Selenium WebDriver
- Configurable headless mode
- Automatic Chrome driver management

### Monitor Module (`core/monitor.py`)
- Checks slot availability on QVC website
- HTML parsing and slot detection
- Status reporting

### Form Filler Module (`core/form_filler.py`)
- Auto-fills application forms with user data
- Handles form interactions
- Error handling and retry logic

### Notification System (`notifications/`)

**Email Alerts** (`email_alert.py`)
```python
# Send email when slot found
smtp_server = smtp.SMTP_SSL("smtp.gmail.com", 465)
# Requires Gmail app password (not regular password)
```

**Telegram Alerts** (`telegram_alert.py`)
```python
# Send instant Telegram messages
# Requires bot token and chat ID
```

**Twilio Alerts** (`twilio_alert.py`)
```python
# Send calls and WhatsApp messages
# Requires Twilio account credentials
```

---

## 📊 Activity Logging

All events are logged to `logs/activity.log`:

```
2026-04-05 14:30:22 [INFO] Checking for available slots...
2026-04-05 14:30:25 [INFO] SLOT FOUND!
2026-04-05 14:30:26 [INFO] Sending email notification...
2026-04-05 14:30:27 [INFO] Form filled for Ahmed Ali
```

Monitor in real-time:
```bash
tail -f logs/activity.log
```

---

## 🔐 Security Notes

⚠️ **Important:**

1. **Email Password**: Use [Gmail App Password](https://support.google.com/accounts/answer/185833), not your regular password
2. **API Tokens**: Never commit credentials to version control
3. **User Data**: Keep `users/users.json` secure (contains personal info)
4. **Telegram Bot**: Keep token private
5. **Twilio Credentials**: Protect Account SID and Auth Token

**Best Practice:**
```bash
# Use environment variables instead of hardcoding
import os
EMAIL_PASSWORD = os.getenv('QVC_EMAIL_PASSWORD')
```

---

## 🛠️ Dependencies

| Package | Purpose |
|---------|---------|
| `selenium` | Browser automation |
| `webdriver-manager` | Chrome driver auto-install |
| `requests` | HTTP requests |
| `tkinter` | GUI (included with Python) |

---

## 📱 Notifications Walkthrough

### When slot is found:
1. **Console Alert**: Immediate console notification
2. **Email**: Sends alert email
3. **Telegram**: Instant bot message
4. **WhatsApp**: WhatsApp text message
5. **Call**: Phone call notification

### User triggers:
1. Sees notification
2. Logs into QVC website
3. Handles CAPTCHA
4. System waits for form completion
5. Continues monitoring if needed

---

## 🐛 Common Issues & Solutions

### Issue: *Chrome driver not found*
**Solution:** `webdriver-manager` will auto-download. If manual:
```bash
pip install webdriver-manager --upgrade
```

### Issue: *Email not sending*
**Causes & Solutions:**
- ❌ Using regular Gmail password → Use [App Password](https://support.google.com/accounts/answer/185833)
- ❌ Less secure apps disabled → Enable in Gmail settings
- ❌ Wrong email credentials → Verify `config.py`

### Issue: *Telegram no notifications*
**Check:**
- Is bot token correct?
- Is chat ID correct?
- Is bot added to your chat?
- Is `NOTIFY_TELEGRAM = True`?

### Issue: *Twilio calls not working*
**Check:**
- Account has credits?
- Phone numbers in E.164 format (+country_code)?
- Correct SID and token?

---

## 📈 Performance Tips

1. **Reduce check interval** (faster detection):
   ```python
   CHECK_INTERVAL = 10  # Check every 10 seconds
   ```

2. **Use headless mode** (saves resources):
   ```python
   HEADLESS = True
   ```

3. **Monitor multiple users** efficiently with active flags in `users.json`

4. **Run on cloud server** for 24/7 monitoring

---

## 📚 API Reference

### Notification Functions

```python
from notifications.notifier import notify

notify(user)  # Send all enabled notifications to user
```

### Slot Monitoring

```python
from core.monitor import is_slot_available

available = is_slot_available(driver)  # Returns True if slot found
```

### Form Automation

```python
from core.form_filler import fill_form

fill_form(driver, user)  # Auto-fills form with user data
```

---

## 🤝 Contributing

Feel free to submit issues, feature requests, or improvements.

---

## ⚖️ Legal Disclaimer

This tool is for personal educational purposes. Users are responsible for:
- Complying with Qatar Visa Center Terms of Service
- Following local laws and regulations
- Respecting website terms

The author is not responsible for misuse or account bans.

---

## 📞 Support

For issues or questions:
1. Check the **Common Issues** section above
2. Review `logs/activity.log` for error details
3. Verify all credentials in `config.py`
4. Test each notification channel independently

---

## 📝 License

This project is provided as-is for personal use.

---

## 🎯 Roadmap

- [ ] Database support for history tracking
- [ ] Web dashboard for remote monitoring
- [ ] Email scheduling
- [ ] Multiple browser support
- [ ] Webhook integrations

---

**Last Updated:** April 5, 2026  
**Status:** ✅ Active & Maintained
