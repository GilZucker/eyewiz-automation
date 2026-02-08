import time

import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.StagingLoginPage import StagingLoginPage
from utils.browser_setup import get_chrome_driver


# Fixture: setup/teardown driver
@pytest.fixture(scope="function")
def driver():
    driver = get_chrome_driver()
    yield driver
    driver.quit()


# Fixture: wait instance
@pytest.fixture(scope="function")
def wait(driver):
    return WebDriverWait(driver, 15)


# Fixture: screenshot on failure
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            screenshot_path = f"failure_{item.nodeid.replace('::', '_')}.png"
            driver.save_screenshot(screenshot_path)
            print(f"📸 Screenshot saved: {screenshot_path}")


# The actual test
def test_login_success(driver, wait):
    page = StagingLoginPage(driver)

    try:
        page.login("admin@eyeclick.com", "EyeClick@2023", wait)

        dashboard_locator = (By.CSS_SELECTOR, "#__next")
        wait.until(EC.visibility_of_element_located(dashboard_locator))

        print("✅ Login successful – Eyewiz dashboard visible")

    except Exception as e:
        # Take screenshot on failure
        driver.save_screenshot("login_failure.png")
        print(f"❌ Test failed: {e}")
        raise  # Re-raise to mark test as failed


