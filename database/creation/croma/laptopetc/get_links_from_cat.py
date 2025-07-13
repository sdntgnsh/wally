from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import json
import time

# Start browser (you can also use Firefox, Edge, etc.)
driver = webdriver.Chrome()  # Make sure you have ChromeDriver installed
# <a class="tablinks link L2links" href="/computers-tablets/computer-software/c/30"><h5 class="text l1-sublist-header" style="width: 30rem;">All Computer Software</h5></a>
# Load the page
driver.get("https://www.croma.com/")  # Replace with actual URL

# Wait for page to load
time.sleep(3)

# Find the button/tab that reveals the menu on hover
# hover_element = driver.find_element(By.LINK_TEXT, "Computers & Tablets")  # or use a class/id

# Hover to trigger the hidden menu
actions = ActionChains(driver)
# actions.move_to_element(hover_element).perform()

# Wait for the dropdown to appear
time.sleep(2)

while 1:
    time.sleep(2)
    # Now find the menu div after it has been revealed
    target_div = driver.find_element(By.ID, "nav-bar-l2")

    # Find all links inside the revealed div
    links = target_div.find_elements(By.TAG_NAME, "a")

    # Extract text and href
    link_data = [{"text": link.text.strip(), "href": link.get_attribute("href")} for link in links]

    # Save to JSON
    with open("hover_links.json", "w", encoding="utf-8") as f:
        json.dump(link_data, f, indent=2, ensure_ascii=False)

    print("✅ Links saved to hover_links.json")

# Close browser
driver.quit()
