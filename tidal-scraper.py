from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
import time

# --- Setup download directory ---
download_dir = os.path.expanduser("~/metal")
os.makedirs(download_dir, exist_ok=True)

# --- Setup Chrome options ---
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_experimental_option("prefs", {
    "download.default_directory": download_dir,
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
})

# --- Start Chrome ---
driver = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=chrome_options)
driver.get("https://tidal.squid.wtf/")

# --- Read metal.txt ---
with open("metal.txt", "r") as file:
    metals = [line.strip() for line in file if line.strip()]

for metal in metals:
    print(f"Searching: {metal}")

    # Wait for search box
    search_box = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='Search for anything...']"))
    )

    # Clear + enter text
    search_box.clear()
    search_box.send_keys(metal)

    # Click search button
    search_button = driver.find_element(By.CSS_SELECTOR, "button.search-button")
    search_button.click()

    # Wait for results to load
    time.sleep(5)

    # Try clicking download icon
    try:
        download_icon = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "svg.lucide-download"))
        )
        download_icon.click()
        print(f"Downloaded: {metal}")
    except Exception as e:
        print(f"Failed to download {metal}: {e}")

    time.sleep(3)  # Small delay before next

print("All searches completed.")
driver.quit()

