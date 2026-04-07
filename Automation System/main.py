import json
import time
import logging
import os

from core.browser import create_driver
from core.monitor import is_slot_available
from core.form_filler import fill_form
from notifications.notifier import notify
import config

# ── Logging setup ────────────────────────────────────────────
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/activity.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def load_users():
    with open("users/users.json", "r") as f:
        users = json.load(f)
    return [u for u in users if u.get("active")]


def run():
    users = load_users()
    if not users:
        print("[!] No active users found in users/users.json")
        return

    print(f"[✓] Loaded {len(users)} active user(s).")
    driver = create_driver()

    try:
        while True:
            logger.info("Checking for available slots...")
            print("\n[~] Checking slots...")

            if is_slot_available(driver):
                logger.info("SLOT FOUND!")
                print("[🎉] SLOT AVAILABLE!")

                for user in users:
                    notify(user)
                    fill_form(driver, user)
                    # Pause so user can manually handle CAPTCHA/OTP
                    input(f"\n[→] Press ENTER after completing booking for {user['name']}...")

                break  # Remove this line if you want to keep monitoring after slot found

            else:
                print(f"[✗] No slots. Next check in {config.CHECK_INTERVAL}s...")
                time.sleep(config.CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\n[!] Monitoring stopped by user.")
    finally:
        driver.quit()


if __name__ == "__main__":
    run()
