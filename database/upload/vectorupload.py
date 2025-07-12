from qdrant_client import QdrantClient, models
import os
from dotenv import load_dotenv
import json
import uuid
from pathlib import Path

def get_qdrant_client():
    
    load_dotenv(override=True)
    client = QdrantClient(
        url=os.getenv("QDRANT_ENDPOINT_URI"),
        api_key=os.getenv("QDRANT_API_KEY"),
    )
    return client

def create_collection(collection_name, vector_size=4096):
    client = get_qdrant_client()
    client.create_collection(
        collection_name=collection_name,
        vectors_config=models.VectorParams(size=vector_size, distance=models.Distance.COSINE),
    )

def upload_data(collection_name, data):
    client = get_qdrant_client()
    client.upsert(
    collection_name=collection_name,
    points=[
        models.PointStruct(
            id=data["id"],
            payload=data["payload"],
            vector=data["vector"],
            ),
        ],
    )
    print(f"Uploaded {len(data)} points to {collection_name}")

def create_all_collections():
    
    #----------Category Collections----------

    #----------Croma Collections----------
    create_collection("Televisions & Home Entertainment")
    create_collection("Audio")
    create_collection("Computers & Tablets")
    create_collection("Mobile & Wearables")
    create_collection("Cameras & Imaging")
    create_collection("Kitchen Appliances")
    create_collection("Home Appliances")
    create_collection("Health & Fitness")
    create_collection("Personal Care & Grooming")
    create_collection("Smart Home & Office")
    create_collection("Gaming & Toys")
    create_collection("Accessories & Consumables")
    create_collection("ZipCare")
    
    
    #----------Decathlon Collections----------
    create_collection("clothing")
    create_collection("sports")
    create_collection("footwear")
   

    #----------Dmart Collections----------
    create_collection("Baby Care")
    create_collection("Dairy & Beverages")
    create_collection("Grocery")
    create_collection("Health & Wellness")
    create_collection("Home & Kitchen")
    create_collection("Home Utility & Organisers")
    create_collection("Packaged Food")
    create_collection("Personal Care & Beauty")
    create_collection("Seasonal & More")
    create_collection("Shop By Room")
    create_collection("Stationery")


def upload_multiple_products(collection_name, batch_data):
    
    
    client = get_qdrant_client()
    print(f"Uploading {len(batch_data)} products to {collection_name} (one by one)")

    for data in batch_data:
        print(f"Uploading {data['id']} to {collection_name}")
        try:
            client.upsert(
                collection_name=collection_name,
                points=[
                    models.PointStruct(
                        id=data["id"],
                        payload=data["payload"],
                        vector=data["vector"],
                    )
                ],
            )
        except Exception as exc:
            print(f"[UPLOAD ERROR] Failed to upload id {data['id']} to {collection_name}: {exc}")


def upload_croma_data():
    # for each product in the database database\data\preprocessed_products\croma_items
    # devied them into batch based on collection name
    # 
    # product data = {
    #   "name": "nedis Foot Warmer (Detachable Controller, PEFW110CGY, Grey)_1", 
    #   "image": "https://media-ik.croma.com/prod/https://media.croma.com/image/upload/v1636733235/Croma%20Assets/Miscellanous/5K%20SKU_Images/Images/242154_w6pqed.png", 
    # "url": "https://www.croma.com/nedis-foot-warmer-detachable-controller-pefw110cgy-grey-/p/242154", 
    # "price": {"selling_price": 4154.0, "mrp": 4515.22, "discount": 8}, 
    # "description": "Why Buy  Nedis Foot Warmer Six heat settings for extra comfort Machine washable Auto shut off after 90 minutes 
    #                 Buy Nedis Foot Warmer and give yourself a much needed and relaxing session in the convenience of your home. This electric 
    #                 foot warmer from Nedis has six heat levels, a detachable controller, and a digital display. The 31x25x27 cm warmer's lining is machine washable for your convenience. Thanks to the Nedis Foot Warmer 's price, it can be purchased without hesitation. This electric foot warmer auto shuts off after 90 minutes and offers protection from overheating. So, get clicking and quickly pick the Nedis Foot Warmer online today!", 
    # "short_description": "category: ['Health & Fitness', 'Health Care Products', 'Other Health Care Products']; key_features: ['Foot Warmer', 'Functions: Helps Pain Relief / Relaxation', 'Detachable Controller', 'Portable', '6 Level Speed Setting', '6 Months Warranty']", 
    # "category": 
    #           {
    #               "main": "Electronics", 
    #               "sub": "Personal Care & Grooming", 
    #               "sub_sub": "Massage & Spa Equipment"
    #           }, 
    # "vector": [-0.01660156 , 0.01660156 ...] 
    # }
    # 
    # collection name  = data["category"]["sub"]
    # product id = create id from uuid
    # modify data to as id : product_id , payload : {name : data["name"] , image : data["image"] , url : data["url"] , selling_price : data["price"]["selling_price"] , mrp : data["price"]["mrp"] , discount : data["price"]["discount"] , description : data["description"] , short_description : data["short_description"] , main_category : data["category"]["main"] , sub_category : data["category"]["sub"] , sub_sub_category : data["category"]["sub_sub"]} , vector : data["vector"]
    # create a folder for each collection name in database\data\preprocessed_products\collection_name
    # SAVE PRODUCT AS JSON FILE IN database\data\preprocessed_products\croma\collection_name\product_id.json
    # upload the product to the collection using upload_multiple_products function
    
    base_dir = Path(__file__).resolve().parent.parent / "data" / "preprocessed_products"
    source_dir = base_dir / "croma_items"
    dest_root = base_dir / "croma"

    batches = {}

    for json_file in source_dir.glob("*.json"):
        try:
            with json_file.open("r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as exc:
            print(f"[CROMA] Failed to read {json_file}: {exc}")
            continue

        # Validate mandatory keys
        if "category" not in data or not data["category"].get("sub"):
            print(f"[CROMA] Missing sub category in {json_file}, skipping.")
            continue

        collection_name = data["category"]["sub"].strip()
        product_id = str(uuid.uuid4())

        price_info = data.get("price", {})

        payload = {
            "name": data.get("name"),
            "image": data.get("image"),
            "url": data.get("url"),
            "selling_price": price_info.get("selling_price"),
            "mrp": price_info.get("mrp"),
            "discount": price_info.get("discount"),
            "description": data.get("description"),
            "short_description": data.get("short_description"),
            "main_category": data["category"].get("main"),
            "sub_category": data["category"].get("sub"),
            "sub_sub_category": data["category"].get("sub_sub"),
        }

        record = {
            "id": product_id,
            "payload": payload,
            "vector": data.get("vector", []),
        }

        batches.setdefault(collection_name, []).append(record)

        # Persist transformed product JSON
        dest_dir = dest_root / collection_name
        dest_dir.mkdir(parents=True, exist_ok=True)
        try:
            with (dest_dir / f"{product_id}.json").open("w", encoding="utf-8") as f:
                json.dump(record, f, ensure_ascii=False)
        except Exception as exc:
            print(f"[CROMA] Failed to save transformed product {product_id}: {exc}")

    # Bulk upload for each collection
    for col, batch in batches.items():
        if batch:
            upload_multiple_products(col, batch)


def upload_decathlon_data():
    # for each product in the database database\data\preprocessed_products\decathlon_items
    # devied them into batch based on collection name
    # collection name = data["category"]["main"]
    # product data = {
    #   "name": "nedis Foot Warmer (Detachable Controller, PEFW110CGY, Grey)_1", 
    #   "image": "https://media-ik.croma.com/prod/https://media.croma.com/image/upload/v1636733235/Croma%20Assets/Miscellanous/5K%20SKU_Images/Images/242154_w6pqed.png", 
    #   "url": "https://www.croma.com/nedis-foot-warmer-detachable-controller-pefw110cgy-grey-/p/242154", 
    # "price": 
    # {
    #   "selling_price": 4154.0, 
    #   "mrp": 4515.22, 
    #   "discount": 8
    # }, 
    # "description": "Why Buy  Nedis Foot Warmer Six heat settings for extra comfort Machine washable Auto shut off after 90 minutes 
    #                 Buy Nedis Foot Warmer and give yourself a much needed and relaxing session in the convenience of your home. This electric 
    #                 foot warmer from Nedis has six heat levels, a detachable controller, and a digital display. The 31x25x27 cm warmer's lining is machine washable for your convenience. Thanks to the Nedis Foot Warmer 's price, it can be purchased without hesitation. This electric foot warmer auto shuts off after 90 minutes and offers protection from overheating. So, get clicking and quickly pick the Nedis Foot Warmer online today!", 
    # "quantity": "21.9-22.9",
    # "category": 
    #           {
    #               "main": "Electronics", 
    #               "sub": "Personal Care & Grooming", 
    #               "sub_sub": "Massage & Spa Equipment"
    #           }, 
    # "vector": [-0.01660156 , 0.01660156 ...] 
    # }
    # 
    # 
    # product id = create id from uuid
    # modify data to as id : product_id , payload : {name : data["name"] , image : data["image"] , url : data["url"] , selling_price : data["price"]["selling_price"] , mrp : data["price"]["mrp"] , discount : data["price"]["discount"] , description : data["description"] , main_category : data["category"]["main"] , sub_category : data["category"]["sub"] , sub_sub_category : data["category"]["sub_sub"]} , vector : data["vector"]
    # create a folder for each collection name in database\data\preprocessed_products\decathlon\collection_name
    # SAVE PRODUCT AS JSON FILE IN database\data\preprocessed_products\decathlon\collection_name\product_id.json
    # upload the product to the collection using upload_multiple_products function
    
    base_dir = Path(__file__).resolve().parent.parent / "data" / "preprocessed_products"
    source_dir = base_dir / "decathlon_items"
    dest_root = base_dir / "decathlon"

    batches = {}

    for json_file in source_dir.glob("*.json"):
        try:
            with json_file.open("r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as exc:
            print(f"[DECATHLON] Failed to read {json_file}: {exc}")
            continue

        if "category" not in data or not data["category"].get("main"):
            print(f"[DECATHLON] Missing main category in {json_file}, skipping.")
            continue

        collection_name = data["category"]["main"].strip()
        product_id = str(uuid.uuid4())

        price_info = data.get("price", {})

        payload = {
            "name": data.get("name"),
            "image": data.get("image"),
            "url": data.get("url"),
            "selling_price": price_info.get("selling_price"),
            "mrp": price_info.get("mrp"),
            "discount": price_info.get("discount"),
            "description": data.get("description"),
            "main_category": data["category"].get("main"),
            "sub_category": data["category"].get("sub"),
            "sub_sub_category": data["category"].get("sub_sub"),
        }

        record = {
            "id": product_id,
            "payload": payload,
            "vector": data.get("vector", []),
        }

        batches.setdefault(collection_name, []).append(record)

        dest_dir = dest_root / collection_name
        dest_dir.mkdir(parents=True, exist_ok=True)
        try:
            with (dest_dir / f"{product_id}.json").open("w", encoding="utf-8") as f:
                json.dump(record, f, ensure_ascii=False)
        except Exception as exc:
            print(f"[DECATHLON] Failed to save transformed product {product_id}: {exc}")

    for col, batch in batches.items():
        if batch:
            upload_multiple_products(col, batch)


def upload_dmart_data():
    # for each product in the database database\data\preprocessed_products\dmart_items
    # devied them into batch based on collection name
    # collection name = data["category"]["main"]
    # product data = {
    #   "name": "Toyshine Projection Flashlight Torch For Kids 3 Slides - Multicolour : 1 Unit", 
    #   "image": "https://cdn.dmart.in/images/products/JUL210000713xx8JUL24_5_B.jpg", 
    #   "price": {"selling_price": "129.00", "mrp": "599.00", "discount": 78.46}, 
    #   "quantity": "1 U", 
    #   "category": {"main": "Baby Care", "sub": "Activities & Games", "sub_sub": "Baby & Toddler Toys"}, 
    #   "vector": [0.0185546875, 0.006866455078125, 0.00958251953125, ....]
    # }
    # 
    # 
    # product id = create id from uuid
    # modify data to as id : product_id , payload : {name : data["name"] , image : data["image"] , url : data["url"] , selling_price : float(data["price"]["selling_price"]) , mrp : float(data["price"]["mrp"]) , discount : float(data["price"]["discount"]) , description : data["name"] , main_category : data["category"]["main"] , sub_category : data["category"]["sub"] , sub_sub_category : data["category"]["sub_sub"]} , vector : data["vector"]
    # create a folder for each collection name in database\data\preprocessed_products\dmart\collection_name
    # SAVE PRODUCT AS JSON FILE IN database\data\preprocessed_products\dmart\collection_name\product_id.json
    # upload the product to the collection using upload_multiple_products function
    
    base_dir = Path(__file__).resolve().parent.parent / "data" / "preprocessed_products"
    source_dir = base_dir / "dmart_items"
    dest_root = base_dir / "dmart"

    batches = {}

    for json_file in source_dir.glob("*.json"):
        try:
            with json_file.open("r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as exc:
            print(f"[DMART] Failed to read {json_file}: {exc}")
            continue

        if "category" not in data or not data["category"].get("main"):
            print(f"[DMART] Missing main category in {json_file}, skipping.")
            continue

        category_main = data["category"].get("main", "").strip()
        category_sub = data["category"].get("sub", "").strip()

        # Skip unwanted categories as per business rule
        if category_main == "Clothing & Accessories" or (category_main == "Shop By Room" and category_sub == "Kitchen"):
            continue  # Do not upload or save this product

        collection_name = category_main
        product_id = str(uuid.uuid4())

        price_info = data.get("price", {})

        # Convert price values to float if they are strings
        def to_float(val):
            try:
                return float(val)
            except (ValueError, TypeError):
                return None

        payload = {
            "name": data.get("name"),
            "image": data.get("image"),
            "url": data.get("url"),
            "selling_price": to_float(price_info.get("selling_price")),
            "mrp": to_float(price_info.get("mrp")),
            "discount": to_float(price_info.get("discount")),
            "description": data.get("name"),  # Using name as description as per spec
            "main_category": data["category"].get("main"),
            "sub_category": data["category"].get("sub"),
            "sub_sub_category": data["category"].get("sub_sub"),
        }

        record = {
            "id": product_id,
            "payload": payload,
            "vector": data.get("vector", []),
        }

        batches.setdefault(collection_name, []).append(record)

        dest_dir = dest_root / collection_name
        dest_dir.mkdir(parents=True, exist_ok=True)
        try:
            with (dest_dir / f"{product_id}.json").open("w", encoding="utf-8") as f:
                json.dump(record, f, ensure_ascii=False)
        except Exception as exc:
            print(f"[DMART] Failed to save transformed product {product_id}: {exc}")

    for col, batch in batches.items():
        if batch:
            upload_multiple_products(col, batch)


def main():

    upload_croma_data()
    print("Uploaded croma data")
    upload_decathlon_data()
    print("Uploaded decathlon data")
    upload_dmart_data()
    print("Uploaded dmart data")

if __name__ == "__main__":
    main()