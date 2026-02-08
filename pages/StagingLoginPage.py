# --- StagingLoginPage.py ---
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class StagingLoginPage:
    # 1. LOCATORS (Attributes)
    URL = "https://stg-eyewiz.eyeplay.app/"
    USERNAME_FIELD = (By.CSS_SELECTOR, "[type='text']")  # Assuming text input for email/username
    PASSWORD_FIELD = (By.CSS_SELECTOR, "[type='password']")
    SIGNIN_BTN = (By.CSS_SELECTOR, "[type='submit']")
    LOGO = (By.CSS_SELECTOR, ".css-i6vgze")

    def __init__(self, driver: WebDriver):
        self.driver = driver

        # ——— NEW METHOD – PASTE THIS ———

    def handle_cookiebot_banner(self, wait: WebDriverWait, accept_all: bool = True):
        """Clicks Accept All using the nested selector + 3 fallback click methods."""
        try:
            print("🍪 Waiting for cookie banner...")
            # Wait max 3 seconds for banner
            banner = wait.until(
                EC.presence_of_element_located((By.ID, "CybotCookiebotDialog")),
                message="Banner never appeared"
            )
            print("✅ Banner detected in DOM")

            # Your proven nested selector
            button_locator = (
                By.CSS_SELECTOR,
                "#CybotCookiebotDialogBodyButtonsWrapper #CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll"
            )

            # Wait for button
            button = wait.until(EC.element_to_be_clickable(button_locator))
            print(f"📍 Button found: displayed={button.is_displayed()}, enabled={button.is_enabled()}")

            # Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
            time.sleep(0.5)

            # Try 3 click methods (first one that works)
            click_methods = [
                ("Standard Selenium click", lambda: button.click()),
                ("ActionChains click", lambda: ActionChains(self.driver).move_to_element(button).click().perform()),
                ("JavaScript click", lambda: self.driver.execute_script("arguments[0].click();", button))
            ]

            for name, click_func in click_methods:
                try:
                    print(f"🖱️ Trying {name}...")
                    click_func()
                    print(f"✅ SUCCESS with {name}")
                    break
                except Exception as e:
                    print(f"❌ {name} failed: {e}")
                    self.driver.save_screenshot(f"click_fail_{name.replace(' ', '_')}.png")
                    continue

            # Wait for banner to disappear
            print("⏳ Waiting for banner to disappear...")
            wait.until_not(
                EC.presence_of_element_located((By.ID, "CybotCookiebotDialog")),
                message="Banner still visible after click")

        except Exception as e:
            print(f"⚠️  Banner handling failed: {e}")
            self.driver.save_screenshot("cookie_banner catastrophic_fail.png")
            # Take a full page screenshot for debugging
            self.driver.save_screenshot("full_page_debug.png")

    # ————————————————

    # 2. ACTION METHOD
    def login(self, user_email: str, password: str, wait: WebDriverWait):
        """Full login flow: dismiss banner → wait for logo → enter credentials."""
        print("🚀 Starting login process...")
        self.driver.get(self.URL)
        print(f"📍 Navigated to {self.URL}")

        # STEP 1: Handle banner FIRST (before logo)
        print("🍪 Attempting to dismiss cookie banner...")
        self.handle_cookiebot_banner(wait, accept_all=True)
        print("✅ Banner handling complete")

        # STEP 2: Now wait for logo (page is unblocked)
        print("🔍 Waiting for logo...")
        wait.until(EC.visibility_of_element_located(self.LOGO))
        print("✅ Logo visible")

        # STEP 3: Fill login form
        print("⌨️  Typing email...")
        email_el = wait.until(EC.element_to_be_clickable(self.USERNAME_FIELD))
        email_el.clear()
        email_el.send_keys(user_email)

        print("⌨️  Typing password...")
        password_el = self.driver.find_element(*self.PASSWORD_FIELD)
        password_el.clear()
        password_el.send_keys(password)

        print("🖱️  Clicking submit...")
        submit_btn = wait.until(EC.element_to_be_clickable(self.SIGNIN_BTN))
        submit_btn.click()
        print("✅ Login credentials sent")
        time.sleep(3)
