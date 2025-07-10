import requests
from bs4 import BeautifulSoup
import json
import sys
import uuid
import concurrent.futures
import os

def format_description(product_data):
    """Formats a detailed product description from various data points."""
    description_parts = []
    
    desc_obj = product_data.get('description', {})
    
    if desc_obj.get('descriptionShort'):
        description_parts.append(desc_obj['descriptionShort'])
        
    if desc_obj.get('madeFor'):
        description_parts.append(f"\nMade for: {desc_obj['madeFor']}")

    if product_data.get('storageAdvice'):
        description_parts.append(f"\nStorage Advice: {product_data.get('storageAdvice')}")

    if product_data.get('composition'):
        description_parts.append(f"\nComposition: {product_data.get('composition', '').replace('#', ', ')}")

    if product_data.get('warranty'):
        description_parts.append(f"\nWarranty: {product_data.get('warranty')} years")

    technical_info = desc_obj.get('technicalInformation', [])
    if technical_info:
        description_parts.append("\n\nTechnical Information:")
        for tech_info in technical_info:
            description_parts.append(f"- {tech_info.get('name')}: {tech_info.get('description')}")
    
    structuring_info = desc_obj.get('informationConcept', {}).get('structuring', [])
    if structuring_info:
        description_parts.append("\n\nFeatures:")
        for feature in structuring_info:
            description_parts.append(f"- {feature.get('name')}: {feature.get('description')}")

    return "\n".join(description_parts)

def safe_get(data, keys, default=None):
    """Safely get a nested value from a dictionary."""
    for key in keys:
        if not isinstance(data, dict):
            return default
        data = data.get(key)
    return data if data is not None else default

def get_product_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred during the request: {e}", file=sys.stderr)
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    next_data_script = soup.find('script', {'id': '__NEXT_DATA__'})

    if not next_data_script:
        print("Could not find the __NEXT_DATA__ script tag.", file=sys.stderr)
        return
    try:
        json_data = json.loads(next_data_script.string)
    except json.JSONDecodeError as e:
        print(f"An error occurred while parsing JSON: {e}", file=sys.stderr)
        return

    try:
        initial_state = json.loads(json_data['props']['initialState'])
        product_page = initial_state['reducer']['productPage']
        
        active_product = product_page.get('activeProduct')
        if not active_product:
            active_product = product_page.get('productsList', [{}])[0]

        mrp = safe_get(product_page, ['size', 'price', 'mrp'])
        selling_price = safe_get(product_page, ['size', 'price', 'price'])

        if not mrp or not selling_price:
            mrp = safe_get(product_page, ['size', 'priceForFront', 'mrp'], mrp)
            selling_price = safe_get(product_page, ['size', 'priceForFront', 'finalPrice'], selling_price)

        if not mrp or not selling_price:
            mrp = safe_get(product_page, ['selectedArticle', 'priceForFront', 'mrp'], mrp or 0.0)
            selling_price = safe_get(product_page, ['selectedArticle', 'priceForFront', 'finalPrice'], selling_price or 0.0)
        
        discount = 0.0
        if mrp and selling_price and mrp > selling_price:
            discount = round(((mrp - selling_price) / mrp) * 100, 2)

        product_filers = active_product.get('productFilers', [])
        main_category = next((f['values'][0] for f in product_filers if f.get('key') == 'SPORT_GROUP' and f.get('values')), 'N/A')

        images_list = product_page.get('images', active_product.get('images', []))
        image_url = images_list[0].get('url') if images_list else 'N/A'
        product_name = safe_get(active_product, ['description', 'productName'], 'N/A')

        output_data = {
            "name": product_name,
            "url": url,
            "image": image_url,
            "price": {
                "selling_price": float(selling_price or 0.0),
                "mrp": float(mrp or 0.0),
                "discount": discount
            },
            "quantity": safe_get(product_page, ['size', 'attribute', 'attributeValue'], 'N/A'),
            "description": format_description(active_product),
            "category": {
                "main": main_category,
                "sub": safe_get(product_page, ['productCategory', 'name'], 'N/A'),
                "sub_sub": safe_get(active_product, ['nature', 'natureName'], 'N/A')
            }
        }
        product_name = product_name.replace(" ", "_")
        product_name = product_name.replace(".", "")
        product_name = product_name.replace("/", "")
        product_name = product_name.replace(":", "")
        product_name = product_name.replace("(", "")
        product_name = product_name.replace(")", "")
        product_name = product_name.replace("'", "")
        product_name = product_name.replace("\"", "")
        product_name = product_name.replace("-", "_")
        product_name = product_name.replace("&", "_")
        product_name = product_name.replace("+", "_")
        product_name = product_name.replace("=", "_")
        product_name = product_name.replace("?", "")
        product_name = product_name.replace("!", "")
        product_name = product_name.replace("@", "")
        product_name = product_name.replace("|", "")
        product_name = product_name.replace("\\", "")
        product_name = product_name.replace("|", "")
        
        output_dir = 'database/decathlon/output'
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, f'output_{product_name}_{uuid.uuid4()}.json')
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=4, ensure_ascii=False)
            
        print(f"Data saved to {output_file}")

    except (KeyError, IndexError) as e:
        print(f"Failed to parse expected data structure: {e}", file=sys.stderr)
    except Exception as e:
        print(f"An unexpected error occurred during parsing: {e}", file=sys.stderr)
    

def main():
    sitemap_file = 'database/decathlon/sitemap.json'
    try:
        with open(sitemap_file, 'r', encoding='utf-8') as f:
            sitemap_data = json.load(f)
            links = sitemap_data.get('links', [])
            
            if not links:
                print("No links found in sitemap.json")
                return

    except FileNotFoundError:
        print(f"Error: {sitemap_file} not found.")
        return
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from {sitemap_file}.")
        return

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        executor.map(get_product_data, links)


if __name__ == '__main__':
    main()