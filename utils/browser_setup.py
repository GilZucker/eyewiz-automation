from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def get_chrome_driver():
    """
    Returns Chrome driver configured for Azure DevOps (headless, no sandbox).
    Also works locally (will run headless).
    """
    options = Options()

    # Required for Azure Ubuntu agents
    options.add_argument("--headless")  # No GUI
    options.add_argument("--no-sandbox")  # Required for Docker/containers
    options.add_argument("--disable-dev-shm-usage")  # Overcome limited resources
    options.add_argument("--disable-gpu")  # Disable GPU acceleration
    options.add_argument("--disable-extensions")  # No extensions
    options.add_argument("--disable-setuid-sandbox")  # Additional sandbox disable
    options.add_argument("--window-size=1920,1080")  # Set screen size

    # Optional: suppress logging
    options.add_argument("--log-level=3")
    options.add_argument("--silent")

    return webdriver.Chrome(options=options)