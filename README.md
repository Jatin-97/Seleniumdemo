Selenium pytest example

This small example includes a pytest Selenium test that opens https://example.com and checks the page title and heading.

Setup

1. Create and activate a virtual environment (recommended):

   python3 -m venv .venv
   source .venv/bin/activate

2. Install dependencies:

   pip install -r requirements.txt

Run the tests

- Run the tests headless (default):

   pytest -q

- Run with a visible browser (non-headless):

   HEADLESS=0 pytest -q

Notes

- This example uses webdriver-manager to download the correct ChromeDriver automatically.
- Make sure Google Chrome is installed. On macOS you can install Chrome from https://www.google.com/chrome/
- If you prefer Firefox, the test can be adapted to use geckodriver + webdriver-manager for Firefox.
