#combile all of the products from D:\DEV\Wally\backend\wally\database\data\output and save it in a single json file

import os
import json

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

combine_products()








