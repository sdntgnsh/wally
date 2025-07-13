import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException, ElementClickInterceptedException
from concurrent.futures import ThreadPoolExecutor, as_completed

# Load category pages and categories from cleaned JSON
with open("cleaned_links.json", "r", encoding="utf-8") as f:
    category_links = json.load(f)

def create_driver():
    chrome_options = Options()
    # chrome_options.add_argument("--headless")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    return webdriver.Chrome(options=chrome_options)

def scrape_category_page(entry):
    url = entry["href"]
    category = entry["category"]
    print(f"🔍 Scraping category: {category} from {url}")

    driver = create_driver()
    driver.get(url)
    time.sleep(2)

    product_links = set()

    while True:
        time.sleep(0.2)  # Prevent overloading site

        # Find all <a> with '/p/' in href
        a_tags = driver.find_elements(By.TAG_NAME, "a")
        for tag in a_tags:
            href = tag.get_attribute("href")
            if href and "/p/" in href:
                product_links.add(href)

        # Try to click "View More" button
        try:
            view_more_btn = driver.find_element(By.CLASS_NAME, "btn-viewmore")
            view_more_btn.click()
        except (NoSuchElementException, ElementClickInterceptedException):
            break

    driver.quit()

    # Return product links with the category
    return [{"href": link, "category": category} for link in product_links]

# Run concurrent scraping using ThreadPoolExecutor
all_products = []

with ThreadPoolExecutor(max_workers=15) as executor:
    futures = [executor.submit(scrape_category_page, entry) for entry in category_links]
    for future in as_completed(futures):
        result = future.result()
        all_products.extend(result)

# Save final product links with categories
with open("all_product_links.json", "w", encoding="utf-8") as f:
    json.dump(all_products, f, indent=2)

print(f"✅ Scraped {len(all_products)} total product links with categories.")
