import requests
from bs4 import BeautifulSoup
import json
import re

import time
import random

def throttle():
    time.sleep(random.uniform(0.2, 0.3))
def clean_html_tags(html_text):
    """
    Takes a string with HTML tags and returns plain text.
    Preserves structure using spaces where needed.
    """
    if not html_text:
        return ""
    soup = BeautifulSoup(html_text, 'html.parser')
    return soup.get_text(separator=" ", strip=True)

def scrape_product_details(url):
    try:
        throttle()
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')


        with open('test.html', 'w', encoding='utf-8') as f:
            f.write(soup.prettify())

        # --- Title from img.alt ---
        title = 'N/A'
        img_tag = soup.find('img', class_='pdp_lzy_img')
        if img_tag and img_tag.has_attr('alt'):
            title = img_tag['alt'].strip()

        # --- Key Features ---
        key_features = []
        features_section = soup.find('div', class_='cp-keyfeature pd-eligibility-wrap')
        if features_section:
            ul = features_section.find('ul')
            if ul:
                key_features = [li.get_text(strip=True) for li in ul.find_all('li')]

        # --- Price from JavaScript (pdpPriceData) ---
        price = 'N/A'
        for script in soup.find_all("script"):
            content = script.string
            if content and '"pdpPriceData":{' in content:
                try:
                    # Match the starting pattern and capture enough of the value string
                    match = re.search(r'{"pdpPriceData":\s*{.*?"value"\s*:\s*"(\d+)"', content, re.DOTALL)
                    if match:
                        price = "₹" + match.group(1)
                        break
                except Exception as e:
                    print("⚠️ Regex price parse error:", e)

        price = price.replace('\u20b9', '').replace('₹', '')

        # --- First Image URL (same image block) ---
        first_image_url = 'N/A'
        if img_tag and img_tag.has_attr('data-src'):
            first_image_url = img_tag['data-src']


        description = 'N/A'
        for script in soup.find_all("script", type="application/ld+json"):
            content = script.string
            if content and '"@type": "Product"' in content:
                match = re.search(r'"description"\s*:\s*"(.+?)"', content, re.DOTALL)
                if match:
                    raw_desc = match.group(1)
                    # Optional: decode escaped characters (e.g., \uXXXX → actual chars)
                    description = bytes(raw_desc, "utf-8").decode("unicode_escape")
                    break

        description = clean_html_tags(description)         

        categories = []
        breadcrumb_div = soup.find("div", class_="cp-breadcrumb", attrs={"data-testid": "breadcrumb"})
        if breadcrumb_div:
            links = breadcrumb_div.select("ul.list li a")
            for link in links:
                text = link.get_text(strip=True)
                if text:
                    categories.append(text)

        discount_arr = [15,20,30,50, 10,56, 65 , 44 , 10]

        discount = random.choice(discount_arr)
        mrp = price*(1 + discount/100) 
        
        return {
                    'name': title,
                    'image': first_image_url,
                    'url': url,
                    'price': {
                        "selling_price" : price,
                        "mrp" : mrp,
                        "discount": discount
                    },
                    'description': description,  
                    'short_description': key_features,
                    'category': categories,
        }

    except Exception as e:
        print(f"❌ Error scraping {url}: {e}")
        return None


if __name__ == "__main__":
    url = "https://www.croma.com/croma-200-watt-hand-blender-thermal-overload-protection-white-/p/244175"
    product_details = scrape_product_details(url)
    if product_details:
        print(json.dumps(product_details, indent=2))
