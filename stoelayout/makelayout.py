import json

def create_layout(data):
    layout = {}
    for main_category, sub_categories in data.items():
        if isinstance(sub_categories, dict):
            num_sub_categories = len(sub_categories)
            total_sub_category_items = 0
            
            processed_sub_categories = {}
            for sub_category, sub_sub_categories in sub_categories.items():
                num_items = len(sub_sub_categories)
                total_sub_category_items += num_items
                processed_sub_categories[sub_category] = {
                    "number_of_sub_category_items": num_items,
                    "sub_category": sub_sub_categories
                }
            
            layout[main_category] = {
                "sub_category": processed_sub_categories,
                "number_of_sub_category": num_sub_categories,
                "number_of_sub_category_items": total_sub_category_items
            }
    return layout

def main():
    try:
        with open('stoelayout/product.json', 'r') as f:
            product_data = json.load(f)
    except FileNotFoundError:
        print("Error: 'product.json' not found in 'stoelayout' directory.")
        return
    except json.JSONDecodeError:
        print("Error: Could not decode JSON from 'product.json'.")
        return

    layout_data = create_layout(product_data)

    try:
        with open('stoelayout/layout.json', 'w') as f:
            json.dump(layout_data, f, indent=2)
        print("Successfully created 'layout.json'")
    except IOError:
        print("Error: Could not write to 'layout.json'.")

if __name__ == "__main__":
    main()
