from openai import OpenAI
from qdrant_client import QdrantClient, models
import os
from dotenv import load_dotenv
import json
import uuid
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed


def get_nebius_client():
    load_dotenv(override=True)
    client = OpenAI(
        base_url="https://api.studio.nebius.com/v1/",
        api_key=os.getenv(f"NEBIUS_API_KEY_1")
    )
    return client
def get_embeddings(input):
    
    client = get_nebius_client()
    response = client.embeddings.create(
        model="Qwen/Qwen3-Embedding-8B",
        input=input
    )
    
    return response.data[0].embedding

def get_embeddings_for_croma(product:dict):
    text=product["short_description"]
    try:  
        embedding = get_embeddings(text)
        return embedding
    except Exception as e:
        return None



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

def upload_remaining_croma_products():
    """Upload the *remaining* Croma products.

    1. Read ``database/creation/croma/croma_scraped_remaining.json`` – this file is expected to contain a
       list of product dictionaries.
    2. Generate an embedding for every product **in parallel** using ``get_embeddings_for_croma``.
    3. Build the payload in the same shape as ``upload_croma_data``.
    4. Persist the transformed JSON under ``data/preprocessed_products/croma/{collection}/{id}.json``.
    5. Upsert the points to Qdrant, batching per collection (sub-category).
    """

    # Paths
    base_dir = Path(__file__).resolve().parent.parent  # database/
    json_path = base_dir / "creation" / "croma" / "croma_scraped_remaining.json"
    dest_root = base_dir / "data" / "preprocessed_products" / "croma_remaining"

    try:
        with json_path.open("r", encoding="utf-8") as f:
            products = json.load(f)
    except Exception as exc:
        print(f"[CROMA-REMAINING] Failed to read {json_path}: {exc}")
        return

    if not isinstance(products, list):
        products = [products]

    # All products will be stored in this single collection.
    fixed_collection = "Computers & Tablets"

    # Helper to safely convert prices to float
    def to_float(val):
        try:
            return float(val)
        except (ValueError, TypeError):
            return None

    def transform_product(product: dict):
        """Return (collection_name, record) or None on failure."""
        category = product.get("category", {})
        collection_name = category.get("sub")
        if not collection_name:
            print("[CROMA-REMAINING] Skipping product without sub-category:", product.get("name"))
            return None

        # Generate embedding – key 1 by default
        vector = get_embeddings_for_croma(product)
        if vector is None:
            print("[CROMA-REMAINING] Embedding failed for:", product.get("name"))
            return None

        product_id = str(uuid.uuid4())
        price_info = product.get("price", {})

        payload = {
            "name": product.get("name"),
            "image": product.get("image"),
            "url": product.get("url"),
            "selling_price": to_float(price_info.get("selling_price")),
            "mrp": to_float(price_info.get("mrp")),
            "discount": to_float(price_info.get("discount")),
            "description": product.get("description"),
            "short_description": product.get("short_description"),
            "main_category": category.get("main"),
            "sub_category": category.get("sub"),
            "sub_sub_category": category.get("sub_sub"),
        }

        record = {
            "id": product_id,
            "payload": payload,
            "vector": vector,
        }

        # Persist transformed JSON for traceability (optional but kept)
        dest_dir = dest_root / fixed_collection
        dest_dir.mkdir(parents=True, exist_ok=True)
        try:
            with (dest_dir / f"{product_id}.json").open("w", encoding="utf-8") as f_out:
                json.dump(record, f_out, ensure_ascii=False)
        except Exception as exc:
            print(f"[CROMA-REMAINING] Failed to save transformed product {product_id}: {exc}")

        # Upload immediately as a single point
        try:
            client = get_qdrant_client()
            client.upsert(
                collection_name=fixed_collection,
                points=[models.PointStruct(id=record["id"], payload=record["payload"], vector=record["vector"])],
            )
            print(f"[CROMA-REMAINING] Uploaded {product_id} to {fixed_collection}")
        except Exception as exc:
            print(f"[CROMA-REMAINING] Failed to upload {product_id}: {exc}")

        return None

    # Run the embedding, transformation and upload in parallel
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 4) as executor:
        list(as_completed([executor.submit(transform_product, p) for p in products]))


def main():
    upload_remaining_croma_products()
    

if __name__ == "__main__":
    main()