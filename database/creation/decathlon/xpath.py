import json
import sys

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

def main():
    """
    Parses product data from nextdata.json and saves it to output.json.
    """
    try:
        with open('database/decathlon/nextdata.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print("Error: nextdata.json not found. Run scraper.py first.", file=sys.stderr)
        return
    except json.JSONDecodeError:
        print("Error: Could not decode JSON from nextdata.json.", file=sys.stderr)
        return

    initial_state_str = data.get('props', {}).get('initialState')
    if not initial_state_str:
        print("Error: 'initialState' not found in nextdata.json", file=sys.stderr)
        return

    try:
        initial_state = json.loads(initial_state_str)
    except json.JSONDecodeError:
        print("Error: Could not decode 'initialState' JSON string.", file=sys.stderr)
        return
        
    reducer = initial_state.get('reducer', {})
    product_page = reducer.get('productPage', {})
    if not product_page:
        print("Error: 'productPage' not found in initialState.reducer.", file=sys.stderr)
        return

    active_product = product_page.get('activeProduct')
    if not active_product:
        products_list = product_page.get('productsList', [])
        if products_list:
            active_product = products_list[0]
        else:
            print("Error: 'activeProduct' and 'productsList' not found in productPage.", file=sys.stderr)
            return

    selected_article = product_page.get('selectedArticle', {})
    price_info = selected_article.get('priceForFront', {})
    selling_price = price_info.get('finalPrice', 0.0)
    mrp = price_info.get('mrp', 0.0)
    
    discount = 0.0
    if mrp and selling_price and mrp > selling_price:
        discount = round(((mrp - selling_price) / mrp) * 100, 2)

    product_filers = active_product.get('productFilers', [])
    main_category = next((f['values'][0] for f in product_filers if f.get('key') == 'SPORT_GROUP' and f.get('values')), 'N/A')

    images_list = product_page.get('images', active_product.get('images', []))
    image_url = images_list[0].get('url') if images_list else 'N/A'


    output_data = {
        "name": active_product.get('description', {}).get('productName', 'N/A'),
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

    try:
        with open('database/decathlon/output.json', 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=4, ensure_ascii=False)
        print("Successfully created output.json")
    except IOError as e:
        print(f"Error writing to output.json: {e}", file=sys.stderr)

if __name__ == '__main__':
    main()