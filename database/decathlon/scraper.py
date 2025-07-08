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
        
        # Save the nextdata.json file for debugging
        with open('database/decathlon/nextdata.json', 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=4, ensure_ascii=False)

    except json.JSONDecodeError as e:
        print(f"An error occurred while parsing JSON: {e}", file=sys.stderr)
        return

    # Now, read from the file we just saved
    with open('database/decathlon/nextdata.json', 'r', encoding='utf-8') as f:
        json_data_from_file = json.load(f)

    try:
        initial_state = json.loads(json_data_from_file['props']['initialState'])
        product_page = initial_state['reducer']['productPage']
        
        active_product = product_page.get('activeProduct')
        if not active_product:
            active_product = product_page.get('productsList', [{}])[0]

        size_data = product_page.get('size', {})
        price_info = size_data.get('price', {})
        mrp = price_info.get('mrp')
        selling_price = price_info.get('price')

        if not mrp or not selling_price:
            price_info = size_data.get('priceForFront', {})
            mrp = price_info.get('mrp', mrp)
            selling_price = price_info.get('finalPrice', selling_price)

        if not mrp or not selling_price:
            selected_article = product_page.get('selectedArticle', {})
            price_info = selected_article.get('priceForFront', {})
            selling_price = price_info.get('finalPrice', selling_price or 0.0)
            mrp = price_info.get('mrp', mrp or 0.0)
        
        discount = 0.0
        if mrp and selling_price and mrp > selling_price:
            discount = round(((mrp - selling_price) / mrp) * 100, 2)

        product_filers = active_product.get('productFilers', [])
        main_category = next((f['values'][0] for f in product_filers if f.get('key') == 'SPORT_GROUP' and f.get('values')), 'N/A')

        images_list = product_page.get('images', active_product.get('images', []))
        image_url = images_list[0].get('url') if images_list else 'N/A'

        # Get the product name from the description object
        product_name = active_product.get('description', {}).get('productName', 'N/A')

        # Get the product name from the description object
        output_data = {
            "name": product_name,
            "url": url,
            "image": image_url,
            "price": {
                "selling_price": float(selling_price),
                "mrp": float(mrp),
                "discount": discount
            },
            "quantity": product_page.get('size', {}).get('attribute', {}).get('attributeValue', 'N/A'),
            "description": format_description(active_product),
            "category": {
                "main": main_category,
                "sub": product_page.get('productCategory', {}).get('name', 'N/A'),
                "sub_sub": active_product.get('nature', {}).get('natureName', 'N/A')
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