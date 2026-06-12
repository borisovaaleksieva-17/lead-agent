# lead-gen-agent/agent/tools/prebid_tools.py

import re
import time
import logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException

from google.adk.tools import ToolContext
from ..shared import is_valid_domain_syntax

logger = logging.getLogger(__name__)


def find_prebid_version_tool(tool_context: ToolContext, domain: str) -> str:
    """
    Finds the Prebid.js version on a domain by checking browser console logs with a debug flag.
    """
    if not is_valid_domain_syntax(domain):
        return "Error: Invalid domain syntax."

    site_url = domain if domain.startswith(('http://', 'https://')) else 'https://' + domain
    timeout = 15

    # --- Optimized Chrome Options ---
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--log-level=3")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.set_capability('goog:loggingPrefs', {'browser': 'ALL'})

    driver = None
    try:
        # --- Initialize WebDriver ---
        logger.info(f"Starting browser for Prebid check on {site_url}...")
        # Note: This setup assumes chromedriver is available in your system's PATH.
        driver = webdriver.Chrome(options=chrome_options)
        debug_url = f"{site_url}?pbjs_debug=true"
        driver.get(debug_url)

        logger.info(f"Checking logs for Prebid version (up to {timeout} seconds)...")

        # --- Reliable Polling Loop ---
        version_pattern = re.compile(r'Prebid\.js v(\d+\.\d+\.\d+)')
        found_version = None

        for i in range(timeout):
            logs = driver.get_log("browser")
            for entry in logs:
                message = entry.get('message', '')
                match = version_pattern.search(message)
                if match:
                    found_version = match.group(1)
                    break
            if found_version:
                break
            time.sleep(1)

        # --- Report Results ---
        if found_version:
            result_string = f"Detected Prebid.js version on {domain}: {found_version}"
            logger.info(result_string)
            return result_string
        else:
            result_string = f"Prebid.js not detected on {domain}. Reason: Timed out after {timeout} seconds."
            logger.warning(result_string)
            return result_string

    except WebDriverException as e:
        error_message = f"A WebDriver error occurred while checking {domain}: {e}"
        logger.error(error_message)
        return f"Error: {error_message}"
    finally:
        # --- Teardown ---
        if driver:
            logger.info("Closing browser.")
            driver.quit()