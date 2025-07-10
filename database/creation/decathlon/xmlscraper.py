import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import json
import concurrent.futures
import os, tempfile, uuid

def get_all_links_from_sitemap(sitemap_url):
    response = requests.get(sitemap_url)
    soup = BeautifulSoup(response.text, 'xml')
    links = []
    for link in soup.find_all('loc'):
        links.append(link.text)
    return links

def save_data(data):
    with open('database/decathlon/sitemap.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def main():
    website= "https://www.decathlon.in/sitemap-products.xml"
    links = get_all_links_from_sitemap(website)
    data = {
        "links": links
    }
    save_data(data)

if __name__ == "__main__":
    main()



