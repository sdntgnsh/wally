import json

with open("tools.json", "r", encoding="utf-8") as f:
    tools = json.load(f)

names = []
invalid_entries = []

for tool in tools:
    if isinstance(tool, dict) and "name" in tool:
        names.append(tool["name"])
    else:
        invalid_entries.append(tool)

duplicates = set(name for name in names if names.count(name) > 1)

if duplicates:
    print("❌ Duplicate tool names found:", duplicates)
else:
    print("✅ No duplicate tool names.")

if invalid_entries:
    print("\n⚠️ Invalid tool definitions (missing 'name'):")
    for entry in invalid_entries:
        print(json.dumps(entry, indent=2))
