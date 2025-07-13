import json
from urllib.parse import urlparse

# Load from JSON file
with open("hover_links.json", "r", encoding="utf-8") as f:
    raw_links = json.load(f)

filtered_links = []

for item in raw_links:
    href = item.get("href", "")
    parsed = urlparse(href)
    path_parts = parsed.path.strip("/").split("/")

    for keyword in ["computers-tablets", "gaming"]:
        if keyword in path_parts:
            idx = path_parts.index(keyword)
            category_parts = []

            # Collect all valid segments after the keyword
            for part in path_parts[idx + 1:]:
                if part.isnumeric() or len(part) <= 1:
                    continue
                category_parts.append(part)

            if category_parts:
                item["category"] = "/".join(category_parts)
                filtered_links.append(item)
            break  # only process the first matching keyword

# Save to cleaned JSON file
with open("cleaned_links.json", "w", encoding="utf-8") as f:
    json.dump(filtered_links, f, indent=2, ensure_ascii=False)

# Optional: Print a preview
print(json.dumps(filtered_links, indent=2, ensure_ascii=False))
