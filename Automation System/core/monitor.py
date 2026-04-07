import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import config

logger = logging.getLogger(__name__)

SLOT_UNAVAILABLE_KEYWORDS = [
    "no slots available",
    "no appointment available",
    "fully booked",
    "no dates available",
    "slot not available"
]


def is_slot_available(driver):
    try:
        driver.get(config.URL)

        # Wait for passport field to appear — means page loaded
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "input[placeholder='Passport Number']")
            )
        )
        time.sleep(2)

        page_text = driver.page_source.lower()
        for keyword in SLOT_UNAVAILABLE_KEYWORDS:
            if keyword in page_text:
                logger.info(f"Keyword found: '{keyword}' — no slot")
                return False

        logger.info("No unavailable keyword found — slot may be available!")
        return True

    except Exception as e:
        logger.error(f"Slot check error: {e}")
        return False
