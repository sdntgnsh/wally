import requests
import gzip
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
import json
import time
import random



def get_product_urls_from_sitemap(sitemap_url):
    """
    Downloads a gzipped sitemap, decompresses it, and extracts all the URLs.
    """
    try:
        
        response = requests.get(sitemap_url)
        response.raise_for_status()  # Raise an exception for bad status codes

        # Decompress the gzipped content
        xml_content = gzip.decompress(response.content)

        # Parse the XML content
        root = ET.fromstring(xml_content)
        urls = [elem.text for elem in root.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
        return urls
    except requests.exceptions.RequestException as e:
        print(f"Error fetching sitemap {sitemap_url}: {e}")
        return []
    except gzip.BadGzipFile as e:
        print(f"Error decompressing sitemap {sitemap_url}: {e}")
        return []
    except ET.ParseError as e:
        print(f"Error parsing XML for sitemap {sitemap_url}: {e}")
        return []

def scrape_product_page(product_url):
    """
    Scrapes the product title, key features, and price from a product page.
    """
    try:
        response = requests.get(product_url)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')

        # Scrape product title
        title_element = soup.find(class_='pd-title pd-title-normal')
        title = title_element.text.strip() if title_element else 'N/A'

        # Scrape key features
        key_features_element = soup.find(class_='cp-keyfeature pd-eligibility-wrap')
        if key_features_element:
            features_list = key_features_element.find_all('li')
            key_features = [feature.text.strip() for feature in features_list]
        else:
            key_features = []

        # Scrape price
        price_element = soup.find(class_='pdp-product-price')
        price = price_element.text.strip() if price_element else 'N/A'

        return {
            'url': product_url,
            'title': title,
            'price': price,
            'key_features': key_features
        }
    except requests.exceptions.RequestException as e:
        print(f"Error fetching product page {product_url}: {e}")
        return None

if __name__ == "__main__":
    sitemap_urls = [
        "https://www.croma.com/sitemaps/Homepage.gz",
"https://www.croma.com/sitemaps/Content.gz https://www.croma.com/sitemaps/BrandCatAndProd.gz https://www.croma.com/sitemaps/hdd-capacity/c/sg-desktopstoragespecification-hddcapacity.gz",
"https://www.croma.com/sitemaps/screen-size-in-inches/c/sg-televisionscreenspecifications-size-inches.gz https://www.croma.com/sitemaps/installation-services/c/136.gz",
"https://www.croma.com/sitemaps/energy-efficiency-star-rating-/c/sg-haenergystandards-energyefficiency-starrating.gz",
"https://www.croma.com/sitemaps/brand-color/c/sg-productaesthetics-color.gz",
"https://www.croma.com/sitemaps/ssd-capacity/c/sg-desktopstoragespecification-ssdcapacity.gz https://www.croma.com/sitemaps/washer-capacity/c/sg-washerdryerfeatures-washercapacity.gz https://www.croma.com/sitemaps/home/c/ph12.gz",
"https://www.croma.com/sitemaps/ssd-capacity/c/sg-storagespecification-ssdcapacity.gz",
"https://www.croma.com/sitemaps/air-cooler-capacity-litres-/c/sg-aircoolercategory-aircoolercapacity.gz",
"https://www.croma.com/sitemaps/type-of-ignition/c/sg-gs%26ccategory-typeofignition.gz",
"https://www.croma.com/sitemaps/capacity/c/sg-geysercategory-capacity.g",
"https://www.croma.com/sitemaps/chimney-size/c/sg-eccategory-chimneysize.gz https://www.croma.com/sitemaps/health-fitness/c/11.gz",
"https://www.croma.com/sitemaps/display-size-in-inches-/c/sg-laptopscreenspecifications-size.gz https://www.croma.com/sitemaps/capacity/c/sg-s%26ccategory-capacity.gz",
"https://www.croma.com/sitemaps/digital/c/ph11.gz",
"https://www.croma.com/sitemaps/internal-storage/c/sg-m%26tstoragespecifications-internalstorage.gz",
"https://www.croma.com/sitemaps/indefinite-entertainment/c/184.gz",
"https://www.croma.com/sitemaps/gpu-model/c/sg-graphicprocessor-model.gz",
"https://www.croma.com/sitemaps/screen-protection-plans/c/128.gz",
"https://www.croma.com/sitemaps/services/c/ph13.gz",
"https://www.croma.com/sitemaps/capacity/c/sg-sdcategory-capacity.gz https://www.croma.com/sitemaps/model-series/c/sg-manufacturerdetails-modelseries.gz",
"https://www.croma.com/sitemaps/phones-wearables/c/1.gz",
"https://www.croma.com/sitemaps/televisions-accessories/c/997.gz",
"https://www.croma.com/sitemaps/dial-size/c/sg-wtphysicalattributes-dialsize.gz",
"https://www.croma.com/sitemaps/battery-capacity/c/sg-pbcategory-capacity.gz https://www.croma.com/sitemaps/ram/c/sg-m%26tstoragespecifications-ram.gz https://www.croma.com/sitemaps/accessories/c/8.gz",
"https://www.croma.com/sitemaps/limited-time-offer/c/3223.gz https://www.croma.com/sitemaps/zipcare/c/323.gz",
"https://www.croma.com/sitemaps/screen-size-in-inches/c/sg-desktopscreenspecifications-screensizeininches.gz",
"https://www.croma.com/sitemaps/package-quantity/c/sg-papercategory-packagequantity.gz",
"https://www.croma.com/sitemaps/dryer-capacity/c/sg-dryerfeatures-dryercapacity.gz",
"https://www.croma.com/sitemaps/kitchen-appliances/c/864.gz",
"https://www.croma.com/sitemaps/lens-specification/c/sg-cameracategory-lensspecification.gz",
"https://www.croma.com/sitemaps/capacity/c/sg-dishwashercategory-capacity.gz",
"https://www.croma.com/sitemaps/home-appliances/c/5.gz",
"https://www.croma.com/sitemaps/grooming-personal-care/c/1021.gz",
"https://www.croma.com/sitemaps/cameras-accessories/c/2.gz",
"https://www.croma.com/sitemaps/hdd-capacity/c/sg-consolestoragespecifications-hddcapacity.gz",
"https://www.croma.com/sitemaps/gaming/c/7.gz https://www.croma.com/sitemaps/audio-video/c/292.gz",
"https://www.croma.com/sitemaps/computers-tablets/c/3.gz https://www.croma.com/sitemaps/campaign/c/3000.gz",
"https://www.croma.com/sitemaps/capacity-l-/c/sg-refrigeratorcategory-netrefrigeratorcapacity.gz",
"https://www.croma.com/sitemaps/ssd-capacity/c/sg-cpustoragespecification-ssdcapacity.gz",
"https://www.croma.com/sitemaps/screen-size-in-inches/c/sg-monitorscreenspecifications-screensize-in-inches.gz",
"https://www.croma.com/sitemaps/ram/c/sg-laptopinternalmemory-ram.gz",
"https://www.croma.com/sitemaps/capacity/c/sg-s%26tcategory-slicecapacity.gz",
"https://www.croma.com/sitemaps/kettle-capacity/c/sg-kettlecategory-kettlecapacity.g",
"https://www.croma.com/sitemaps/ring-size/c/sg-srphysicalattributes-ringsize.gz",
"https://www.croma.com/sitemaps/band-color/c/sg-wtphysicalattributes-bandcolor.gz",
"https://www.croma.com/sitemaps/frame-size/c/sg-framedetails-framesize.gz",
"https://www.croma.com/sitemaps/top-brands/c/topbrands.gz",
"https://www.croma.com/sitemaps/digital/computers-peripherals/tower-pcs/c/ph110219.gz",
"https://www.croma.com/sitemaps/connectivity/c/sg-t%26icategory-connectivity.g",
"https://www.croma.com/sitemaps/air-suction-capacity/c/sg-eccategory-airsuctioncapacity.gz",
"https://www.croma.com/sitemaps/smart-devices/c/3002.gz https://www.croma.com/sitemaps/schedule-a-service-/c/147.gz",
"https://www.croma.com/sitemaps/ram/c/sg-cpuinternalmemory-ram.gz",
"https://www.croma.com/sitemaps/air-conditioner-capacity/c/sg-airconditionercategory-airconditionercapacity.gz",
"https://www.croma.com/sitemaps/capacity/c/sg-m%26ocategory-capacity.gz",
"https://www.croma.com/sitemaps/no-of-burners/c/sg-gs%26ccategory-noofcooktops.gz",
"https://www.croma.com/sitemaps/hdd-capacity/c/sg-cpustoragespecification-hddcapacity.gz",
"https://www.croma.com/sitemaps/Store.gz https://www.croma.com/sitemaps/Unboxed.gz",
    ]

    all_product_urls = []
    for sitemap in sitemap_urls:
        print(f"Processing sitemap: {sitemap}")
        urls = get_product_urls_from_sitemap(sitemap)
        all_product_urls.extend(urls)
        print(f"Found {len(urls)} URLs in this sitemap.")

    print(f"\nFound a total of {len(all_product_urls)} product URLs.\n")

    # Scrape each product URL
    print(all_product_urls)


    with open("croma_links.json", "w") as file:
        json.dump(all_product_urls, file, indent=2)