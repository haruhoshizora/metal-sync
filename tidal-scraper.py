from selenium import webdriver
from selenium.webdriver.common.by import By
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

wait = WebDriverWait(driver, 20)

# --- Open Settings ---
try:
    settings_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Settings')]"))
    )
    settings_button.click()
    print("Opened Settings menu.")
    time.sleep(2)

    # --- Select High Quality ---
    high_quality_option = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'High Quality')]"))
    )
    high_quality_option.click()
    print("Selected High Quality mode.")
    time.sleep(1)

    # --- Close Settings by clicking the same button again ---
    settings_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Settings')]"))
    )
    settings_button.click()
    print("Closed Settings menu.")
    time.sleep(2)

except Exception as e:
    print(f"Could not set High Quality mode: {e}")

# --- STEP 4: Click "Albums" tab ---
try:
    albums_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Albums')]"))
    )
    albums_button.click()
    print("Switched to Albums mode.")
    time.sleep(2)
except Exception as e:
    print(f"Could not switch to Albums mode: {e}")

# --- Read album names from metal.txt ---
with open("metal.txt", "r") as file:
    albums = [line.strip() for line in file if line.strip()]

# --- Loop through albums ---
for album in albums:
    print(f"Searching for album: {album}")

    # Wait for search box
    search_box = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='Search for anything...']"))
    )

    # Clear + enter text
    search_box.clear()
    search_box.send_keys(album)

    # Click search
    search_button = driver.find_element(By.CSS_SELECTOR, "button.search-button")
    search_button.click()

    # Wait for results
    time.sleep(5)

    # Try clicking download icon
    try:
        download_icon = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "svg.lucide-download"))
        )
        download_icon.click()
        print(f"Downloaded album: {album}")
    except Exception as e:
        print(f"Failed to download album '{album}': {e}")

    time.sleep(600)  # Wait 10 minutes before next download

print("All albums processed.")
driver.quit()

