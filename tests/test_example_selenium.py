import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="module")
def driver():
    opts = Options()
    # Run headless by default; set HEADLESS=0 in your env to see the browser
    if os.environ.get("HEADLESS", "1") in ("1", "true", "True"):
        # Use modern headless flag; fallback to --headless if needed
        try:
            opts.add_argument("--headless=new")
        except Exception:
            opts.add_argument("--headless")
        opts.add_argument("--disable-gpu")
        opts.add_argument("--no-sandbox")
    opts.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=opts)
    yield driver
    driver.quit()


def test_example_domain_title(driver):
    driver.get("https://example.com")
    assert "Example Domain" in driver.title


def test_example_heading(driver):
    driver.get("https://example.com")
    # Check that the main heading text is present
    h1 = driver.find_element("css selector", "h1")
    assert h1.text.strip() == "Example Domain"
