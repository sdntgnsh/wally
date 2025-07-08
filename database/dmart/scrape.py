import json
from concurrent.futures import ThreadPoolExecutor
from .scrapepage import scrape_dmart_category
from pathlib import Path
import re

def scrape_and_save(category_info: dict):
    """
    Scrapes a single category and saves the results to a JSON file.
    The filename is derived from the category info.
    """
    # Sanitize category names to create a valid filename
    main_cat = category_info.get("main", "unknown")
    sub_cat = category_info.get("sub", "unknown")
    sub_sub_cat = category_info.get("sub_sub", "unknown")
    
    # Replace invalid filename characters
    filename = f"{main_cat}_{sub_cat}_{sub_sub_cat}.json"
    safe_filename = re.sub(r'[\\/*?:"<>|]',"", filename)
    
    output_dir = Path(__file__).parent / "products"
    output_path = output_dir / safe_filename

    try:
        products = scrape_dmart_category(category_info)
        
        if products:
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(products, f, indent=4, ensure_ascii=False)
            print(f"Saved {len(products)} products to {safe_filename}")
        else:
            print(f"No products found for {safe_filename}")
            
    except Exception as e:
        print(f"Error scraping {category_info.get('link')}: {e}")


def main():
    """
    Scrapes all categories from links.json in parallel and saves each
    category's results to a separate JSON file.
    """
    links_path = Path(__file__).parent / "links.json"
    output_dir = Path(__file__).parent / "products"
    
    # Create the output directory if it doesn't exist
    output_dir.mkdir(exist_ok=True)
    
    with open(links_path, "r", encoding="utf-8") as f:
        links = json.load(f)

    with ThreadPoolExecutor(max_workers=8) as executor:
        executor.map(scrape_and_save, links)

    print("Scraping complete.")


if __name__ == "__main__":
    main()

