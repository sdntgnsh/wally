import json
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from scrape_from_links import scrape_product_details  # your existing function
import time
import random

INPUT_FILE = "final_links.json"
OUTPUT_FILE = "croma_scraped_remaining.json"

def throttle():
    time.sleep(random.uniform(0.5, 2))

# Load URL + category pairs
with open(INPUT_FILE, "r") as f:
    all_items = json.load(f)

# Filter valid items with URLs containing '/p/'
product_items = [item for item in all_items if "/p/" in item.get("href", "")]

results = []
batch_size = 100

def process_batch(batch_index, batch):
    batch_results = []
    with ThreadPoolExecutor(max_workers=5) as executor:
        future_to_data = {
            executor.submit(
                scrape_product_details,
                item["href"],
                item["category"] 
            ): item["href"]
            for item in batch
        }

        for future in as_completed(future_to_data):
            url = future_to_data[future]
            try:
                data = future.result()
                if data:
                    batch_results.append(data)
            except Exception as e:
                print(f"❌ Error in {url}: {e}")
    return batch_results

# Iterate over batches
for i in range(0, len(product_items), batch_size):
    batch = product_items[i:i+batch_size]
    print(f"\n🔄 Processing batch {i//batch_size + 1} ({len(batch)} items)")
    batch_result = process_batch(i//batch_size, batch)
    results.extend(batch_result)

    # ✅ Save progress every batch
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"✅ Saved {len(results)} total products so far")

print("\n🎉 Done scraping all products!")
