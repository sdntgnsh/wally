from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import json
import re
import time
from pathlib import Path
from typing import List, Dict
from selenium.common.exceptions import TimeoutException


# -------------------------- CONFIG -------------------------- #
OUT_PATH = Path(__file__).parent / "output.json"
WAIT_TIME = 10  # seconds
SCROLL_PAUSE = 1  # seconds

# -------------------------- DRIVER -------------------------- #

def get_driver():
    """Return a maximised Chrome WebDriver (NOT headless)."""
    options = Options()
    # NOT headless – user explicitly requested a non-headless browser
    options.add_argument("--start-maximized")
    

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    # Implicit waits compliment explicit waits we use later
    driver.implicitly_wait(3)
    return driver


# -------------------------- SCROLLING -------------------------- #

def scroll_page(driver: webdriver.Chrome):
    """Scrolls to the bottom until no more products are loaded."""
    last_height = driver.execute_script("return document.body.scrollHeight")

    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(SCROLL_PAUSE)
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height


# -------------------------- PRODUCT COLLECTION -------------------------- #

PRODUCT_CARD_XPATH = (
    "//div[@class='MuiGrid-root MuiGrid-item MuiGrid-grid-xs-12 MuiGrid-grid-sm-6 MuiGrid-grid-md-4 MuiGrid-grid-lg-auto MuiGrid-grid-xl-auto mui-style-tlgnrr']"
)


def get_all_products(driver: webdriver.Chrome):
    """Scroll page & return list of WebElements for all product cards."""
    scroll_page(driver)
    return driver.find_elements(By.XPATH, PRODUCT_CARD_XPATH)


# -------------------------- PRODUCT DETAILS -------------------------- #

def _extract_number(text: str) -> float:
    text = re.sub(r"[^0-9.]", "", text)
    try:
        return float(text)
    except ValueError:
        return 0.0


def get_product_image(card):
    try:
        img_div = card.find_element(
            By.XPATH,
            ".//div[contains(@class, 'vertical-card_image__yNgf2')]",
        )
        style = img_div.get_attribute("style")
        match = re.search(r'url\("([^"]+)"\)', style)
        link = match.group(1) if match else ""
        link = link.replace("_P.jpg", "_B.jpg")
        return link
    except Exception:
        return ""


def get_product_name(card):
    try:
        return card.find_element(By.XPATH, ".//div[@class='vertical-card_title__pMGg9']").text.strip()
    except Exception:
        return ""


def get_product_price(card):
    price_elems = card.find_elements(By.XPATH, ".//span[@class='vertical-card_amount__80Zwk']")
    mrp = selling = 0.0
    if len(price_elems) >= 2:
        mrp = _extract_number(price_elems[0].text)
        selling = _extract_number(price_elems[1].text)
    discount = round(((mrp - selling) / mrp) * 100, 2) if mrp else 0.0
    return {
        "selling_price": f"{selling:.2f}",
        "mrp": f"{mrp:.2f}",
        "discount": discount,
    }


def get_product_quantity(card):
    try:
        return (
            card.find_element(By.XPATH, ".//span[@style='padding-left: 0px;']")
            .text.strip()
        )
    except Exception:
        return ""


def get_product_details(card, category_info):
    
    data = {
        "name": get_product_name(card),    
        "image": get_product_image(card),
        "price": get_product_price(card),
        "quantity": get_product_quantity(card),
        "category": {
            "main": category_info.get("main"),
            "sub": category_info.get("sub"),
            "sub_sub": category_info.get("sub_sub"),
        }
    }
    return data

def scrape_dmart_category(category_info: Dict):
    scraped_products: List[Dict] = []
    driver = get_driver()
    try:
        driver.get(category_info["link"])

        # DMart often shows a pincode modal on first visit.
        try:
            pincode_input = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.ID, "pincodeInput"))
            )
            pincode_input.send_keys("400001")  # Using a Mumbai pincode

            start_shopping_button = driver.find_element(By.XPATH, "//button[text()='START SHOPPING']")
            start_shopping_button.click()

            # Wait for the page to reload/update after setting pincode
            time.sleep(2)
        except TimeoutException:
            # If no pincode modal appears within 10 seconds, assume it's not needed
            print("Pincode modal not found or not required, proceeding...")

        # Ensure the product grid is present before we start scrolling
        WebDriverWait(driver, WAIT_TIME).until(
            EC.presence_of_element_located((By.XPATH, PRODUCT_CARD_XPATH))
        )

        # Scroll & collect every product card on the page
        for card in get_all_products(driver):
            details = get_product_details(card, category_info)
            if details.get("name"):
                scraped_products.append(details)

    finally:
        try:
            driver.quit()
        except Exception as e:
            print(f"Error closing browser: {e}")
    return scraped_products