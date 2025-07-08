import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import json
import concurrent.futures
import os, tempfile, uuid

website= "https://www.dmart.in/sitemap.xml"

response = requests.get(website)

soup = BeautifulSoup(response.text, 'xml')


def get_all_links():
    links = []
    for link in soup.find_all('loc'):
        links.append(link.text)
    return links


def get_all_links_from_sitemap(sitemap_url):
    response = requests.get(sitemap_url)
    soup = BeautifulSoup(response.text, 'xml')
    links = []
    for link in soup.find_all('loc'):
        links.append(link.text)
    return links


# Helper to create a headless Chrome driver


def process_link(link):
    driver = webdriver.Chrome()
    driver.get(link)
    category = get_product_category(driver)
    driver.quit()
    if category:
        data = {"link": link, "main": category["main"], "sub": category["sub"], "sub_sub": category["sub_sub"]}
        print(data)
        return data
    return None


def filter_links(links, max_workers: int = 8):
    data = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        for result in executor.map(process_link, links):
            if result:
                data.append(result)
    return data


def get_product_category(driver: webdriver.Chrome):
    # Breadcrumb texts – may or may not exist depending on depth
    cats = driver.find_elements(By.XPATH, "//ol/li/div/a/div")
    cat_texts = [c.text.strip() for c in cats if c.text.strip()]
    if len(cat_texts) < 3:
        return None

    main = cat_texts[0] 
    sub = cat_texts[1] 
    sub_sub = cat_texts[2] 
    return {"main": main, "sub": sub, "sub_sub": sub_sub}

#save the data to a json file
def save_data(data):
    with open('data.json', 'w') as f:
        json.dump(data, f)


data = filter_links(get_all_links_from_sitemap(website))
save_data(data)