# --- StagingLoginPage.py ---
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
        """Reliably dismisses the CybotCookiebot banner (works in 2025)"""
        try:
            wait.until(EC.presence_of_element_located((By.ID, "CybotCookiebotDialog")))
            print("Cookiebot banner detected.")

            button_id = (
                "CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll"  # Allow all
                if accept_all else
                "CybotCookiebotDialogBodyLevelButtonPreferences"  # Allow selection
            )

            button = wait.until(EC.presence_of_element_located((By.ID, button_id)))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
            self.driver.execute_script("arguments[0].click();", button)

            print(f"Clicked '{button_id}' via JavaScript → banner dismissed.")

            # Wait for banner to disappear
            WebDriverWait(self.driver, 5).until_not(
                EC.presence_of_element_located((By.ID, "CybotCookiebotDialog"))
            )

        except Exception as e:
            print("No cookie banner or already accepted → continuing.")

    # ————————————————

    # 2. ACTION METHOD
    def login(self, user_email: str, password: str, wait: WebDriverWait):
        """Navigates to the page, handles cookie banner, then logs in."""
        self.driver.get(self.URL)

        # Wait for page to start loading
        wait.until(EC.visibility_of_element_located(self.LOGO))

        # Handle Cookiebot FIRST - this unblocks the login form
        self.handle_cookiebot_banner(wait, accept_all=True)  # Change to False if you want "Allow selection"

        # Now the login fields are interactable
        email_el = wait.until(EC.element_to_be_clickable(self.USERNAME_FIELD))
        email_el.clear()
        email_el.send_keys(user_email)

        password_el = self.driver.find_element(*self.PASSWORD_FIELD)
        password_el.clear()
        password_el.send_keys(password)

        submit_btn = wait.until(EC.element_to_be_clickable(self.SIGNIN_BTN))
        submit_btn.click()

        print("✅ Login credentials sent.")
