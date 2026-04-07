import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)


def fill_form(driver, user: dict):
    try:
        wait = WebDriverWait(driver, 15)

        # ── Passport Number ──────────────────────────────────
        passport_field = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input[placeholder='Passport Number']")
        ))
        passport_field.clear()
        passport_field.send_keys(user["passport"])
        time.sleep(0.5)

        # ── Visa Number ──────────────────────────────────────
        visa_field = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input[placeholder='Visa Number']")
        ))
        visa_field.clear()
        visa_field.send_keys(user["visa"])
        time.sleep(0.5)

        logger.info(f"Form filled for {user['name']}")
        print(f"[✓] Passport & Visa filled for {user['name']}")
        print("[!] Please enter Captcha manually to proceed.")

    except Exception as e:
        logger.error(f"Form fill error: {e}")
        print(f"[✗] Form fill failed: {e}")
