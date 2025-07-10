#combile all of the products from D:\DEV\Wally\backend\wally\database\data\output and save it in a single json file

import os
import json
import random

def combine_products():
    products = []
    for file in os.listdir("database/data/products"):
        file_path = os.path.join("database/data/products", file)
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    products.extend(data)
                else:
                    products.append(data)
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            print(f"Could not process file {file_path}: {e}")

    with open("database/data/dmart_products.json", "w", encoding="utf-8") as f:
        json.dump(products, f, indent=4)

    products = []
    for file in os.listdir("database/data/output"):
        file_path = os.path.join("database/data/output", file)
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    products.extend(data)
                else:
                    products.append(data)
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            print(f"Could not process file {file_path}: {e}")
            
    with open("database/data/decathlon_products.json", "w", encoding="utf-8") as f:
        json.dump(products, f, indent=4)

def clean_croma_products():
    """
    Reads raw Croma scrape, drops any product with missing fields,
    and writes out a cleaned list where each item has:

      {
        "name": str,
        "image": str,
        "url": str,
        "price": {
          "selling_price": float,
          "mrp": float,
          "discount": int
        },
        "description": str,
        "short_description": str
      }
    """
    def create_discount():
        # 70% chance of picking a non-zero discount between 5% and 30%
        return random.randint(5, 30) if random.random() < 0.7 else 0

    def to_float(s):
        # strip commas, convert to float
        return float(s.replace(",", "").strip())

    def calc_mrp(selling_price, discount_pct):
        # Avoid division by zero if discount_pct is 0
        if discount_pct == 0:
            return selling_price
        # MRP such that after discount_pct it becomes selling_price
        return round(selling_price * 100 / (100 - discount_pct), 2)

    # Load raw data
    with open("database/data/croma_scraped_products.json", "r", encoding="utf-8") as f:
        raw_products = json.load(f)

    cleaned = []
    for prod in raw_products:
        # Drop any product with missing or empty core fields
        if (
            prod.get("name") in (None, "N/A")
            or prod.get("image") in (None, "N/A")
            or prod.get("price") in (None, "N/A")
            or not prod.get("category")
            or not prod.get("key_features")
            or prod.get("description") in (None, "N/A")
        ):
            continue

        # Parse the price string into a float
        selling_price = to_float(prod["price"])

        # Generate discount and MRP
        discount_pct = create_discount()
        mrp = calc_mrp(selling_price, discount_pct)

        # Build the cleaned product record
        cleaned.append({
            "name": prod["name"],
            "image": prod["image"],
            "url": prod["url"],
            "price": {
                "selling_price": selling_price,
                "mrp": mrp,
                "discount": discount_pct
            },
            "description": prod["description"],
            # embed both lists in one string
            "short_description": (
                f"category: {prod['category']}; "
                f"key_features: {prod['key_features']}"
            )
        })

    # Write out cleaned data
    with open("database/data/croma_products.json", "w", encoding="utf-8") as f:
        json.dump(cleaned, f, indent=4)

def create_dmart_category():
    products_file = "database/data/products/dmart.json"
    output_file = "database/data/category/dmart.json"

    try:
        with open(products_file, "r", encoding="utf-8") as f:
            products = json.load(f)
    except FileNotFoundError:
        print(f"Error: Products file not found at {products_file}")
        return
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from {products_file}")
        return

    categories = {}
    if isinstance(products, list):
        for product in products:
            category_info = product.get("category")
            if not category_info or not all(k in category_info for k in ["main", "sub", "sub_sub"]):
                continue

            main = category_info["main"]
            sub = category_info["sub"]
            sub_sub = category_info["sub_sub"]

            if main not in categories:
                categories[main] = {}
            
            if sub not in categories[main]:
                categories[main][sub] = []

            if sub_sub not in categories[main][sub]:
                categories[main][sub].append(sub_sub)

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(categories, f, indent=4)
    
    print(f"Successfully created D-Mart category file at {output_file}")


if __name__ == "__main__":
    # clean_croma_products()
    create_dmart_category()







