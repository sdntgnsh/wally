from database.preprocessing.perprosesser import get_product_category,get_product_category_for_dmart
# from embedding import get_embeddings_for_croma, get_embeddings_for_decathlon  # removed – embedding logic no longer handled here
from tqdm import tqdm

import os
import json
import concurrent.futures
import logging

# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    filename=os.path.join(LOG_DIR, "preprocessing.log"),
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s",
)

# Shortcut
logger = logging.getLogger(__name__)


def runner_for_croma():
    """Pre-process all Croma products.

    1. Load raw products from ``database/data/products/croma.json``.
    2. In parallel, enrich each product with category information via
       ``get_product_category``.
    3. Persist the enriched products to **individual files** under
       ``database/data/preprocessed_products/croma_items/`` for crash-safety.
    4. Also export a single consolidated JSON to
       ``database/data/preprocessed_products/croma.json``.
    """

    # Paths
    products_path = os.path.join("database", "data", "products", "croma.json")

    # Final combined output
    preprocessed_path = os.path.join("database", "data", "preprocessed_products", "croma.json")

    # Per-item persistence directory (for crash-safety)
    preprocessed_items_dir = os.path.join("database", "data", "preprocessed_products", "croma_items")

    # Ensure the output directory exists
    os.makedirs(preprocessed_items_dir, exist_ok=True)
    os.makedirs(os.path.dirname(preprocessed_path), exist_ok=True)

    # Load products
    with open(products_path, "r", encoding="utf-8") as f:
        products = json.load(f)

    keys_cycle = [1, 2, 3]

    def _process(idx_prod):
        idx, prod = idx_prod
        key = keys_cycle[idx % len(keys_cycle)]  # rotate keys evenly

        product_file = os.path.join(preprocessed_items_dir, f"{idx}.json")

        # Skip if already processed — allows safe resume
        if os.path.exists(product_file):
            logger.info("Croma product skipped (already processed) | idx=%s", idx)
            return

        # Category enrichment (mutates copy)
        prod_with_cat = get_product_category(prod.copy(), "croma", key)

        # Persist immediately for crash-safety
        with open(product_file, "w", encoding="utf-8") as pf:
            json.dump(prod_with_cat, pf, ensure_ascii=False)

        logger.info("Croma product processed & saved | idx=%s key=%s name=%s", idx, key, prod.get("name", ""))

    # Run in parallel – IO-bound network calls benefit from threads
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(32, len(products))) as executor:
        futures = [executor.submit(_process, (idx, prod)) for idx, prod in enumerate(products)]

        for fut in tqdm(concurrent.futures.as_completed(futures), total=len(futures), desc="Croma", unit="prod"):
            fut.result()  # propagate exceptions if any

    logger.info("Croma run completed – processed %s products", len(products))

    # Combine individual files into single JSON (ordered by index)
    processed_products = []
    for idx in range(len(products)):
        with open(os.path.join(preprocessed_items_dir, f"{idx}.json"), "r", encoding="utf-8") as pf:
            processed_products.append(json.load(pf))

    with open(preprocessed_path, "w", encoding="utf-8") as f:
        json.dump(processed_products, f, indent=4, ensure_ascii=False)

    logger.info("Croma run consolidated into single JSON – %s products", len(processed_products))


def runner_for_decathlon():
    """Pre-process Decathlon products (category enrichment only)."""
    # Paths
    products_path = os.path.join("database", "data", "products", "decathlon.json")

    # Final combined output
    preprocessed_path = os.path.join("database", "data", "preprocessed_products", "decathlon.json")

    # Per-item directory
    preprocessed_items_dir = os.path.join("database", "data", "preprocessed_products", "decathlon_items")

    os.makedirs(preprocessed_items_dir, exist_ok=True)
    os.makedirs(os.path.dirname(preprocessed_path), exist_ok=True)

    # Load products
    with open(products_path, "r", encoding="utf-8") as f:
        products = json.load(f)

    keys_cycle = [1, 2, 3]

    def _process(idx_prod):
        idx, prod = idx_prod
        key = keys_cycle[idx % len(keys_cycle)]

        product_file = os.path.join(preprocessed_items_dir, f"{idx}.json")

        if os.path.exists(product_file):
            logger.info("Decathlon product skipped (already processed) | idx=%s", idx)
            return

        prod_with_cat = get_product_category(prod.copy(), "decathlon", key)

        with open(product_file, "w", encoding="utf-8") as pf:
            json.dump(prod_with_cat, pf, ensure_ascii=False)

        logger.info("Decathlon product processed & saved | idx=%s key=%s name=%s", idx, key, prod.get("name", ""))

    with concurrent.futures.ThreadPoolExecutor(max_workers=min(32, len(products))) as executor:
        futures = [executor.submit(_process, (idx, prod)) for idx, prod in enumerate(products)]

        for fut in tqdm(concurrent.futures.as_completed(futures), total=len(futures), desc="Decathlon", unit="prod"):
            fut.result()

    # Combine individual files
    processed_products = []
    for idx in range(len(products)):
        with open(os.path.join(preprocessed_items_dir, f"{idx}.json"), "r", encoding="utf-8") as pf:
            processed_products.append(json.load(pf))

    with open(preprocessed_path, "w", encoding="utf-8") as f:
        json.dump(processed_products, f, indent=4, ensure_ascii=False)

    logger.info("Decathlon run consolidated into single JSON – %s products", len(processed_products))


def combine_json():
    """Combine all preprocessed Croma products into one JSON file."""
     # Final combined output
    preprocessed_path = os.path.join("database", "data", "preprocessed_products", "croma.json")

    # Per-item persistence directory (for crash-safety)
    preprocessed_items_dir = os.path.join("database", "data", "preprocessed_products", "croma_items")

    # Identify preprocessed files
    item_files = [f for f in os.listdir(preprocessed_items_dir) if f.endswith(".json")]
    item_files.sort()

    # Load each file and combine into a single list
    combined = []
    for idx, file in enumerate(item_files):
        with open(os.path.join(preprocessed_items_dir, file), "r", encoding="utf-8") as f:
            data = json.load(f)
            combined.append(data)

    # Persist combined JSON
    with open(preprocessed_path, "w", encoding="utf-8") as f:
        json.dump(combined, f, indent=4, ensure_ascii=False)

    logger.info("Croma run consolidated into single JSON – %s products", len(combined))

def runner_for_dmart():
    """Pre-process Dmart products (category enrichment only)."""
    # Paths
    products_path = os.path.join("database", "data", "products", "dmart.json")

    # Final combined output
    preprocessed_path = os.path.join("database", "data", "preprocessed_products", "dmart.json")

    # Per-item directory
    preprocessed_items_dir = os.path.join("database", "data", "preprocessed_products", "dmart_items")
    
    os.makedirs(preprocessed_items_dir, exist_ok=True)
    os.makedirs(os.path.dirname(preprocessed_path), exist_ok=True)
    
    # Load products
    with open(products_path, "r", encoding="utf-8") as f:
        products = json.load(f)
        
    keys_cycle = [1, 2, 3]

    def _process(idx_prod):
        idx, prod = idx_prod
        key = keys_cycle[idx % len(keys_cycle)]
        
        product_file = os.path.join(preprocessed_items_dir, f"{idx}.json")

        if os.path.exists(product_file):
            logger.info("Dmart product skipped (already processed) | idx=%s", idx)
            return
        
        prod_with_cat = get_product_category_for_dmart(prod.copy(), "dmart", key)
        
         # Persist immediately for crash-safety
        with open(product_file, "w", encoding="utf-8") as pf:
            json.dump(prod_with_cat, pf, ensure_ascii=False)

        logger.info("Dmart product processed & saved | idx=%s key=%s name=%s", idx, key, prod.get("name", ""))

    with concurrent.futures.ThreadPoolExecutor(max_workers=min(32, len(products))) as executor:
        futures = [executor.submit(_process, (idx, prod)) for idx, prod in enumerate(products)]
        
        for fut in tqdm(concurrent.futures.as_completed(futures), total=len(futures), desc="Dmart", unit="prod"):
            fut.result()
            
    # Combine individual files
    processed_products = []
    for idx in range(len(products)):
        with open(os.path.join(preprocessed_items_dir, f"{idx}.json"), "r", encoding="utf-8") as pf:
            processed_products.append(json.load(pf))

    with open(preprocessed_path, "w", encoding="utf-8") as f:
        json.dump(processed_products, f, indent=4, ensure_ascii=False)

    logger.info("Dmart run consolidated into single JSON – %s products", len(processed_products))






if __name__ == "__main__":
  
    runner_for_dmart()
    
