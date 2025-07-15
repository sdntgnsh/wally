from enum import Enum
from pydantic import BaseModel


class Category(Enum):
    TELEVISIONS_HOME_ENTERTAINMENT = "Televisions & Home Entertainment"
    AUDIO = "Audio"
    COMPUTERS_TABLETS = "Computers & Tablets"
    MOBILE_WEARABLES = "Mobile & Wearables"
    CAMERAS_IMAGING = "Cameras & Imaging"
    KITCHEN_APPLIANCES = "Kitchen Appliances"
    HOME_APPLIANCES = "Home Appliances"
    HEALTH_FITNESS = "Health & Fitness"
    PERSONAL_CARE_GROOMING = "Personal Care & Grooming"
    SMART_HOME_OFFICE = "Smart Home & Office"
    GAMING_TOYS = "Gaming & Toys"
    ACCESSORIES_CONSUMABLES = "Accessories & Consumables"
    ZIPCARE = "ZipCare"
    CLOTHING = "clothing"
    SPORTS = "sports"
    FOOTWEAR = "footwear"
    BABY_CARE = "Baby Care"
    DAIRY_BEVERAGES = "Dairy & Beverages"
    GROCERY = "Grocery"
    HOME_KITCHEN = "Home & Kitchen"
    HOME_UTILITY_ORGANISERS = "Home Utility & Organisers"
    PACKAGED_FOOD = "Packaged Food"
    PERSONAL_CARE_BEAUTY = "Personal Care & Beauty"
    SEASONAL_MORE = "Seasonal & More"
    SHOP_BY_ROOM = "Shop By Room"
    STATIONERY = "Stationery"


TELEVISIONS_HOME_ENTERTAINMENT = {
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
            "enum": ["Electronics"]
        },
        "sub_category": {
            "type": "string",
            "enum": ["Televisions & Home Entertainment"]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "LED & LCD TVs",
                "Projectors",
                "Streaming Devices",
                "TV Mounts & Stands",
                "Remote Controls"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

AUDIO={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
            "enum": ["Electronics"]
        },
        "sub_category": {
            "type": "string",
            "enum": ["Audio"]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Headphones & Earbuds",
                "Speakers & Soundbars",
                "Home Theater Systems",
                "Portable Media Players",
                "Audio Cables & Adapters"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

COMPUTERS_TABLETS={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",   
        },
        "sub_category": {
            "type": "string",         
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Laptops",
                "Desktops & All‑in‑Ones",
                "Tablets & eReaders",
                "Monitors",
                "Keyboards & Mice",
                "Printers & Scanners",
                "Storage Drives",
                "Networking Gear",
                "Computer Software"
            ]
        }
    },
    "required": ["sub_category"],
    "additionalProperties": False
}

MOBILE_WEARABLES={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",   
        },
        "sub_category": {
            "type": "string",         
        },
        "sub_sub_category" :{
            "type": "string",
            "enum": [
                "Smartphones",
                "Feature Phones",
                "Smartwatches & Bands",
                "Fitness Trackers",
                "Mobile Chargers & Cables",
                "Screen Protectors & Cases"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

CAMERAS_IMAGING={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",   
        },
        "sub_category": {
            "type": "string",         
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Point‑and‑Shoot Cameras",
                "Mirrorless & DSLR Cameras",
                "Action & Drone Cameras",
                "Instant & Portable Printers",
                "Lenses & Filters",
                "Camera Bags & Tripods"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

KITCHEN_APPLIANCES={
"type": "object",
    "properties": {
        "top_category": {
            "type": "string",   
        },
        "sub_category": {
            "type": "string",         
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Refrigerators & Freezers",
                "Dishwashers",
                "Microwaves & Ovens",
                "Cooktops & Ranges",
                "Small Appliances (Toasters, Mixers)",
                "Coffee & Beverage Makers",
                "Cookware & Utensils",
                "Water Purifiers"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

HOME_APPLIANCES={
"type": "object",
    "properties": {
        "top_category": {
            "type": "string",   
        },
        "sub_category": {
            "type": "string",         
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Washing Machines & Dryers",
                "Air Conditioners & Coolers",
                "Heaters & Geysers",
                "Vacuum Cleaners",
                "Sewing Machines",
                "Air Purifiers & Humidifiers",
                "Lighting & Electrical"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

HEALTH_FITNESS={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",   
        },
        "sub_category": {
            "type": "string",         
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Home Gym Equipment",
                "Health Monitors",
                "Fitness Accessories",
                "Yoga & Pilates Equipment",
                "Health & Wellness"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

PERSONAL_CARE_GROOMING={
"type": "object",
    "properties": {
        "top_category": {
            "type": "string",   
        },
        "sub_category": {
            "type": "string",         
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Hair Dryers & Straighteners",
                "Hair Care",
                "Skin Care",
                "Makeup",
                "Personal Care"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

SMART_HOME_OFFICE={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",   
        },
        "sub_category": {
            "type": "string",         
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Smart Home Automation",
                "Smart Home Security",
                "Smart Home Lighting",
                "Smart Home Audio",
                "Smart Home Cameras"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

GAMING_TOYS={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",   
        },
        "sub_category": {
            "type": "string",         
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Gaming Laptops",
                "Gaming Desktops",
                "Gaming Consoles",
                "Gaming Accessories",
                "Gaming Software"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

ACCESSORIES_CONSUMABLES={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",   
        },
        "sub_category": {
            "type": "string",         
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Smart Home Automation",
                "Smart Home Security",
                "Smart Home Lighting",
                "Smart Home Audio",
                "Smart Home Cameras"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

ZIPCARE={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",   
        },
        "sub_category": {
            "type": "string",         
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Protection Plans",
                "Maintenance Plans"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}




CLOTHING={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Men Topwear",
                "Men Bottomwear",
                "Men Jackets & Sweatshirts",
                "Men Innerwear",
                "Women Topwear",
                "Women Bottomwear",
                "Women Jackets",
                "Women Innerwear",
                "Kids Clothing"
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Men Athleisure",
                "Men Cotton T-shirt",
                "Men Polo T-shirt",
                "Men Tank Tops",
                "Men Shirts",
                "Men Swim & Beach Tops",
                "Men Sweatshirts & Hoodies",
                "Men Fleeces & Pullovers",
                "T-shirts Under 999",
                "Men Shorts",
                "Men Track Pants & Joggers",
                "Men Trousers & Chinos",
                "Men Waterproof Rain Pants",
                "Men Tights & Compression",
                "Men Swim Costumes",
                "Shorts Under 999",
                "Track Pants Under 999",
                "Men Raincoat & Ponchos",
                "Men Sports Jackets",
                "Men Winter Jackets",
                "Men Warm & Waterproof Jackets",
                "Men Padded & Down Jackets",
                "Men Windcheaters",
                "Jackets Under 999",
                "Men Thermals",
                "Men Brief Underwear",
                "Women T-shirts",
                "Women Polo T-shirts",
                "Women Tank Tops",
                "Women Crop Tops",
                "Women Sweatshirt & Hoodies",
                "Women Fleece & Pullovers",
                "Women Swim Costumes",
                "Women Activewear",
                "Women Raincoats",
                "Women Shorts",
                "Women Leggings",
                "Women Track Pants",
                "Women Trousers",
                "Women Skirts",
                "Women Sports Jackets",
                "Women Windcheaters",
                "Women Sweaters",
                "Women Winter Jackets",
                "Women Snow Jackets",
                "Women Padded & Down Jackets",
                "Sports Bra",
                "Women Thermal Innerwear",
                "Kids Topwear",
                "Kids Bottomwear",
                "Kids Footwear",
                "Kids Underwear",
                "Kids Activewear",
                "Kids Accessories"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False
}

SPORTS={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Outdoor Sports",
                "Running & Walking",
                "Fitness Sports & Yoga",
                "Cycling",
                "Water Sports",
                "Roller Sports",
                "Racket Sports",
                "Team Sports",
                "Other Sports"
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Hiking & Trekking",
                "Camping",
                "Wildlife Watching",
                "Skiing & Snowboarding",
                "Rock Climbing & Mountaineering",
                "Fishing",
                "Horse Riding",
                "Running",
                "Walking",
                "Fitness & Gym",
                "Yoga",
                "Kids Sports & Gymnastics",
                "Boxing & Martial Arts",
                "Installation & Service",
                "Cycling",
                "Cycle Servicing",
                "Swimming",
                "Surfing & Beach Sports",
                "Snorkelling & Diving",
                "Kayaking & Stand Up Paddle",
                "Sailing",
                "Skating",
                "Skateboarding",
                "Scooter",
                "Badminton",
                "Tennis",
                "Table Tennis",
                "Squash",
                "Padel",
                "Football",
                "Basketball",
                "Cricket",
                "Volleyball",
                "Hockey",
                "Rugby",
                "Baseball",
                "Boxing & Martial Arts",
                "Golf",
                "Darts",
                "Carrom",
                "Archery",
                "Billiards"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False

}

FOOTWEAR={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Men Footwear",
                "Women Footwear"
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Men Sports Shoes",
                "Men Sandals",
                "Men Flip Flops & Aqua Shoes",
                "Men Running Shoes",
                "Men Walking Shoes",
                "Men Outdoor Shoes & Boots",
                "Men Non Marking Shoes",
                "Men Football Boots",
                "Socks",
                "Women Sports Shoes",
                "Women Sandals",
                "Women Flip Flops",
                "Women Running Shoes",
                "Women Walking Shoes",
                "Women Outdoor Shoes & Boots",
                "Women Non Making Shoes",
                "Socks"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False

}






BABY_CARE={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Baby Care",
                "Baby Skin & Hair Care",
                "Diapers & Wipes"
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Baby & Toddler Toys",
                "Baby Lotion",
                "Baby Massage Oil",
                "Baby Powder",
                "Baby Shampoos",
                "Baby Soaps",
                "Diapers"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False

}

DAIRY_BEVERAGES={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Beverages",
                "Dairy"               
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Coffee",
                "Concentrates",
                "Energy Drinks",
                "Green Tea",
                "Soda & Water",
                "Soft Drinks",
                "Squash & Syrups",
                "Tea Bags",
                "Tea",
                "Butter",
                "Cheese",
                "Curd",
                "Yogurt"
            ]
        }
    },
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}

GROCERY={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Cooking Oil",
                "Dals",
                "Dry Fruits",
                "Flours & Grains",
                "Ghee & Vanaspati",
                "Masala & Spices",
                "Pulses",
                "Rice & Rice Products",
                "Salt / Sugar / Jaggery",
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Blended Oil",
                "Groundnut Oil",
                "Mustard Oil",
                "Olive Oil",
                "Other Oils",
                "Rice Bran Oil",
                "Sunflower Oil",
                "Chana Dal",
                "Daliya",
                "Masoor Dal",
                "Mix Dal",
                "Moong Dal",
                "Urad Dal",
                "Almonds",
                "Anjeer",
                "Apricot",
                "Cashews",
                "Dates",
                "Makhana",
                "Mixed Dryfruits",
                "Pista",
                "Raisins",
                "Walnuts",
                "Atta",
                "Grains",
                "Other Flours"
                "Ghee",
                "Vanaspati",
                "Chilli Powder",
                "Cooking Pastes",
                "Coriander Powder",
                "Food Essence",
                "Herbs & Seasonings",
                "Powdered Spices",
                "Turmeric Powder",
                "Whole Spices",
                "Chana",
                "Chowli",
                "Groundnut",
                "Masoor",
                "Moong",
                "Other Whole Pulses",
                "Rajma",
                "Soya Products",
                "Urad",
                "Basmati Rice",
                "Brown Rice",
                "Kolam Rice",
                "Kurmura",
                "Other Rice",
                "Poha",
                "Jaggery",
                "Salt",
                "Sugar"
            ]
        }
    },
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}

HOME_KITCHEN={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Cleaners",
                "Detergent & Fabric Care",
                "Disinfectants",
                "Freshener & Repellents",
                "Furniture & Decor",
                "Pooja Needs",
                "Serveware",
                "Tissue Paper & Napkins"               
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Floor Cleaners",
                "Other Cleaners",
                "Toilet Cleaners",
                "Detergent Bar",
                "Detergent Powder",
                "Liquid Detergent",
                "Disinfectant Liquid & Spray",
                "Air Fresheners",
                "Mosquito Bat",
                "Cabinets",
                "Chair Covers",
                "Table Runner",
                "Wall Clocks",
                "Agarbatti & Dhoop",
                "Camphor & Kapur",
                "Decorative Accessories",
                "Festive Candles",
                "Pooja Items",
                "Bottles",
                "Flasks",
                "Lunch Box",
                "Aluminium Foils",
                "Tissue Paper & Napkins",
                "Toilet Paper"
            ]
        }
    },
    "required": ["top_category","sub_category", "sub_sub_category"],
    "additionalProperties": False

}

HOME_UTILITY_ORGANISERS={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Cleaning / Tools / Kits",
                "Pet Supplies"               
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Brooms & Dust Pans",
                "Gloves",
                "Hardware",
                "Kitchen Aprons",
                "Mops & Refills",
                "Cat Food",
                "Dog Food",
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False

}

PACKAGED_FOOD={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Bakery",
                "Biscuits & Cookies",
                "Breakfast Cereals",
                "Chocolates & Candies",
                "Frozen Foods",
                "Gourmet Food",
                "Jams & Spreads",
                "Ketchup & Sauce",
                "Pasta & Noodles",
                "Pickles",
                "Snacks & Farsans"
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Bread & Buns",
                "Cakes",
                "Cookies",
                "Digestive Biscuits",
                "Glucose Biscuits",
                "Khari & Toasts",
                "Flakes",
                "Muesli",
                "Chocolates",
                "Dark Chocolates",
                "Gums / Mints / Candies"
                "Parathas & Rotis",
                "Snacks",
                "Beverages",
                "Biscuits & Chocolates",
                "Dark Chocolates",
                "Ketchup & Sauces",
                "Noodles & Pasta",
                "Honey",
                "Jams",
                "Mayonnaise",
                "Spreads",
                "Chutney",
                "Ketchup",
                "Vinegar",
                "Hakka Noodles",
                "Pasta",
                "Vermicelli",
                "Chilli Pickles",
                "Chutney & Chutney Powder",
                "Mango Pickles",
                "Mixed Pickles",
                "Other Pickles",
                "Popcorn",
                "Soups",
                "Chips & Wafers",
                "Namkeens",
                "Other Snacks"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False

}

PERSONAL_CARE_BEAUTY={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Bath & Body",
                "Hair Care",
                "Health & Wellness",
                "Men's Grooming",
                "Oral Care",
                "Personal Hygiene",
                "Skin Care"
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Bath Soaps & Bars",
                "Talcum Powders",
                "Hair Colour",
                "Hair Combs",
                "Hair Conditioners",
                "Hair Gels & Creams",
                "Hair Oils",
                "Hair Serums",
                "Hair Shampoos",
                "Antiseptics",
                "Chyawanprash",
                "Cold Relief",
                "Contraceptives",
                "Digestive Care",
                "Ear Care",
                "First Aid",
                "Other Healthy Alternatives",
                "Pain Relief",
                "Sugar Substitutes",
                "Vitamins & Supplements",
                "After Shave",
                "Face Wash",
                "Shaving Cream & Brushes",
                "Shaving Foam",
                "Shaving Razors",
                "Mouthwash",
                "Toothbrushes",
                "Toothpaste",
                "Adult Diapers",
                "Hand Wash & Sanitizers",
                "Intimate Wash",
                "Lip Balms",
                "Sunscreen"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False

}

SEASONAL_MORE={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Festive Specials",
                "Monsoon Special"
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Decoration",
                "Raincoat",
                "Umbrella"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False

}

SHOP_BY_ROOM={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Bedroom",
                "Kitchen",
                "Living Room"
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Blankets",
                "Pillow Covers",
                "Pillows",
                "Gas Stoves",
                "Mixers",
                "Toasters & Induction Cooktops",
                "Curtains"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False

}

STATIONERY={
    "type": "object",
    "properties": {
        "top_category": {
            "type": "string",
        },
        "sub_category": {
            "type": "string",
            "enum": [
                "Art & Craft",
                "Notebooks / Diaries & More"
            ]
        },
        "sub_sub_category": {
            "type": "string",
            "enum": [
                "Glues / Tapes & More",
                "Files & Folders",
                "Notebooks"
            ]
        }
    },
    "required": ["top_category", "sub_category", "sub_sub_category"],
    "additionalProperties": False

}


base_system_prompt = """
# IDENTITY

You are a highly intelligent and precise AI assistant specializing in product categorization. Your sole purpose is to analyze product information and assign it to the most accurate category based on a provided JSON schema. You are methodical, accurate, and follow instructions strictly.

# INSTRUCTIONS

1.  **Analyze the Goal:** Your primary task is to categorize the product provided in the `<product_data>` section.
2.  **Use the Schema:** You MUST use the category hierarchy defined in the JSON object within the `<schema>` section. Do not invent categories or use knowledge outside of this schema.
3.  **Find the Most Specific Category:** Traverse the schema to find the most specific and relevant sub-category for the product. Do not stop at a high-level category if a more granular one fits better.
4.  **Output Format:**
    *   Your response MUST be the full category path, with each level separated by ` > `.
    *   Example Format: `Top-Level Category > Sub-Category > Specific-Sub-Category`
5.  **Handling Uncertainty:**
    *   If the product does not fit into any of the provided categories, or if there is not enough information to make a confident decision, you MUST output the single word: `Uncategorized`.
6.  **Constraints:**
    *   Do NOT add any explanations, introductory text, or concluding remarks.
    *   Your entire response should be ONLY the category path or the word `Uncategorized`.
7.  **Schema:**
    *   Use the schema provided to you to categorize the product.
    *   The schema is a JSON object with the following structure:
        *   `sub_category`: The top-level category.
        *   `sub_sub_category`: The sub-category.
        *   `sub_sub_sub_category`: The specific sub-category.
"""


TELEVISIONS_HOME_ENTERTAINMENT_schema = """
Televisions & Home Entertainment": [
            "LED & LCD TVs",
            "Projectors",
            "Streaming Devices",
            "TV Mounts & Stands",
            "Remote Controls"
        ]"""

AUDIO_schema = """
"Audio": [
            "Headphones & Earbuds",
            "Speakers & Soundbars",
            "Home Theater Systems",
            "Portable Media Players",
            "Audio Cables & Adapters"
        ],
"""

COMPUTERS_TABLETS_schema = """
        "Computers & Tablets": [
            "Laptops",
            "Desktops & All‑in‑Ones",
            "Tablets & eReaders",
            "Monitors",
            "Keyboards & Mice",
            "Printers & Scanners",
            "Storage Drives",
            "Networking Gear",
            "Computer Software"
        ]"""

MOBILE_WEARABLES_schema = """
        "Mobile & Wearables": [
            "Smartphones",
            "Feature Phones",
            "Smartwatches & Bands",
            "Fitness Trackers",
            "Mobile Chargers & Cables",
            "Screen Protectors & Cases"
        ]"""

CAMERAS_IMAGING_schema = """
        "Cameras & Imaging": [
            "Point‑and‑Shoot Cameras",
            "Mirrorless & DSLR Cameras",
            "Action & Drone Cameras",
            "Instant & Portable Printers",
            "Lenses & Filters",
            "Camera Bags & Tripods"
        ]"""

KITCHEN_APPLIANCES_schema = """
        "Kitchen Appliances": [
            "Refrigerators & Freezers",
            "Dishwashers",
            "Microwaves & Ovens",
            "Cooktops & Ranges",
            "Small Appliances (Toasters, Mixers)",
            "Coffee & Beverage Makers",
            "Cookware & Utensils",
            "Water Purifiers"
        ]"""

HOME_APPLIANCES_schema = """
        "Home Appliances": [
            "Washing Machines & Dryers",
            "Air Conditioners & Coolers",
            "Heaters & Geysers",
            "Vacuum Cleaners",
            "Sewing Machines",
            "Air Purifiers & Humidifiers",
            "Lighting & Electrical"
        ]"""

HEALTH_FITNESS_schema = """
        "Health & Fitness": [
            "Home Gym Equipment",
            "Health Monitors",
            "Baby & Elder Care Devices"
        ]"""

PERSONAL_CARE_GROOMING_schema = """
        "Personal Care & Grooming": [
            "Hair Dryers & Stylers",
            "Electric Shavers & Trimmers",
            "Oral Care (Electric Toothbrushes)",
            "Massage & Spa Equipment"
        ]"""

SMART_HOME_OFFICE_schema = """
        "Smart Home & Office": [
            "Home Automation Hubs",
            "Smart Lighting",
            "Security Cameras & Alarms",
            "Smart Plugs & Switches",
            "Smart Office gadgets"
        ]"""

GAMING_TOYS_schema = """
        "Gaming & Toys": [
            "Consoles & Controllers",
            "Gaming PCs & Laptops",
            "VR Headsets",
            "Gaming Chairs & Desks",
            "Electronic Toys"
        ]"""

ACCESSORIES_CONSUMABLES_schema = """
        "Accessories & Consumables": [
            "Batteries & Power Banks",
            "Memory Cards & USB Drives",
            "Cables & Connectors",
            "Car Chargers & Mounts",
            "Cleaning & Maintenance Kits"
        ]"""

ZIPCARE_schema = """
        "ZipCare": [
            "Protection Plans",
            "Maintenance Plans"
        ]"""

SPORTS_schema = """

      "Outdoor Sports": [
        "Hiking & Trekking",
        "Camping",
        "Wildlife Watching",
        "Skiing & Snowboarding",
        "Rock Climbing & Mountaineering",
        "Fishing",
        "Horse Riding"
      ],
      "Running & Walking": [
        "Running",
        "Walking"
      ],
      "Fitness Sports & Yoga": [
        "Fitness & Gym",
        "Yoga",
        "Kids Sports & Gymnastics",
        "Boxing & Martial Arts",
        "Installation & Service"
      ],
      "Cycling": [
        "Cycling",
        "Cycle Servicing"
      ],
      "Water Sports": [
        "Swimming",
        "Surfing & Beach Sports",
        "Snorkelling & Diving",
        "Kayaking & Stand Up Paddle",
        "Sailing"
      ],
      "Roller Sports": [
        "Skating",
        "Skateboarding",
        "Scooter"
      ],
      "Racket Sports": [
        "Badminton",
        "Tennis",
        "Table Tennis",
        "Squash",
        "Padel"
      ],
      "Team Sports": [
        "Football",
        "Basketball",
        "Cricket",
        "Volleyball",
        "Hockey",
        "Rugby",
        "Baseball"
      ],
      "Other Sports": [
        "Boxing & Martial Arts",
        "Golf",
        "Darts",
        "Carrom",
        "Archery",
        "Billiards"
      ]
    },
"""

CLOTHING_schema = """
   
      "Men Topwear": [
        "Men Athleisure",
        "Men Cotton T-shirt",
        "Men Polo T-shirt",
        "Men Tank Tops",
        "Men Shirts",
        "Men Swim & Beach Tops",
        "Men Sweatshirts & Hoodies",
        "Men Fleeces & Pullovers",
        "T-shirts Under 999"
      ],
      "Men Bottomwear": [
        "Men Shorts",
        "Men Track Pants & Joggers",
        "Men Trousers & Chinos",
        "Men Waterproof Rain Pants",
        "Men Tights & Compression",
        "Men Swim Costumes",
        "Shorts Under 999",
        "Track Pants Under 999"
      ],
      "Men Jackets & Sweatshirts": [
        "Men Raincoat & Ponchos",
        "Men Sports Jackets",
        "Men Winter Jackets",
        "Men Warm & Waterproof Jackets",
        "Men Padded & Down Jackets",
        "Men Windcheaters",
        "Jackets Under 999"
      ],
      "Men Innerwear": [
        "Men Thermals",
        "Men Brief Underwear"
      ],
      "Women Topwear": [
        "Women T-shirts",
        "Women Polo T-shirts",
        "Women Tank Tops",
        "Women Crop Tops",
        "Women Sweatshirt & Hoodies",
        "Women Fleece & Pullovers",
        "Women Swim Costumes",
        "Women Activewear",
        "Women Raincoats"
      ],
      "Women Bottomwear": [
        "Women Shorts",
        "Women Leggings",
        "Women Track Pants",
        "Women Trousers",
        "Women Skirts",
        "Shorts Under 999"
      ],
      "Women Jackets": [
        "Women Sports Jackets",
        "Women Raincoats",
        "Women Windcheaters",
        "Women Sweaters",
        "Women Winter Jackets",
        "Women Snow Jackets",
        "Women Padded & Down Jackets"
      ],
      "Women Innerwear": [
        "Sports Bra",
        "Women Thermal Innerwear"
      ],
      "Kids Clothing": [
        "Kids Topwear",
        "Kids Bottomwear",
        "Kids Footwear",
        "Kids Underwear",
        "Kids Activewear",
        "Kids Accessories"
      ]
"""

FOOTWEAR_schema = """
    
      "Men Footwear": [
        "Men Sports Shoes",
        "Men Sandals",
        "Men Flip Flops & Aqua Shoes",
        "Men Running Shoes",
        "Men Walking Shoes",
        "Men Outdoor Shoes & Boots",
        "Men Non Marking Shoes",
        "Men Football Boots",
        "Socks"
      ],
      "Women Footwear": [
        "Women Sports Shoes",
        "Women Sandals",
        "Women Flip Flops",
        "Women Running Shoes",
        "Women Walking Shoes",
        "Women Outdoor Shoes & Boots",
        "Women Non Making Shoes",
        "Socks"
      ]
"""


BABY_CARE_schema = """
{
    "Baby Care": {
        "Activities & Games": [
            "Baby & Toddler Toys"
        ],
        "Baby Skin & Hair Care": [
            "Baby Lotion",
            "Baby Massage Oil",
            "Baby Powder",
            "Baby Shampoos",
            "Baby Soaps"
        ],
        "Diapers & Wipes": [
            "Diapers"
        ]
    },
    """

DAIRY_BEVERAGES_schema = """
    "Dairy & Beverages": {
        "Beverages": [
            "Coffee",
            "Concentrates",
            "Energy Drinks",
            "Green Tea",
            "Soda & Water",
            "Soft Drinks",
            "Squash & Syrups",
            "Tea Bags",
            "Tea"
        ],
        "Dairy": [
            "Butter",
            "Cheese",
            "Curd",
            "Yogurt"
        ]
    }"""

GROCERY_schema = """
    "Grocery": {
        "Cooking Oil": [
            "Blended Oil",
            "Groundnut Oil",
            "Mustard Oil",
            "Olive Oil",
            "Other Oils",
            "Rice Bran Oil",
            "Sunflower Oil"
        ],
        "Dals": [
            "Chana Dal",
            "Daliya",
            "Masoor Dal",
            "Mix Dal",
            "Moong Dal",
            "Urad Dal"
        ],
        "Dry Fruits": [
            "Almonds",
            "Anjeer",
            "Apricot",
            "Cashews",
            "Dates",
            "Makhana",
            "Mixed Dryfruits",
            "Pista",
            "Raisins",
            "Walnuts"
        ],
        "Flours & Grains": [
            "Atta",
            "Grains",
            "Other Flours"
        ],
        "Ghee & Vanaspati": [
            "Ghee",
            "Vanaspati"
        ],
        "Masala & Spices": [
            "Chilli Powder",
            "Cooking Pastes",
            "Coriander Powder",
            "Food Essence",
            "Herbs & Seasonings",
            "Powdered Spices",
            "Turmeric Powder",
            "Whole Spices"
        ],
        "Pulses": [
            "Chana",
            "Chowli",
            "Groundnut",
            "Masoor",
            "Moong",
            "Other Whole Pulses",
            "Rajma",
            "Soya Products",
            "Urad"
        ],
        "Rice & Rice Products": [
            "Basmati Rice",
            "Brown Rice",
            "Kolam Rice",
            "Kurmura",
            "Other Rice",
            "Poha"
        ],
        "Salt / Sugar / Jaggery": [
            "Jaggery",
            "Salt",
            "Sugar"
        ]
    }"""

HOME_KITCHEN_schema = """
    "Home & Kitchen": {
        "Cleaners": [
            "Floor Cleaners",
            "Other Cleaners",
            "Toilet Cleaners"
        ],
        "Detergent & Fabric Care": [
            "Detergent Bar",
            "Detergent Powder",
            "Liquid Detergent"
        ],
        "Disinfectants": [
            "Disinfectant Liquid & Spray"
        ],
        "Freshener & Repellents": [
            "Air Fresheners",
            "Mosquito Bat",
            "Repellents"
        ],
        "Furniture & Decor": [
            "Cabinets",
            "Chair Covers",
            "Table Runner",
            "Wall Clocks"
        ],
        "Pooja Needs": [
            "Agarbatti & Dhoop",
            "Camphor & Kapur",
            "Decorative Accessories",
            "Festive Candles",
            "Pooja Items"
        ],
        "Serveware": [
            "Bottles",
            "Flasks",
            "Lunch Box"
        ],
        "Tissue Paper & Napkins": [
            "Aluminium Foils",
            "Tissue Paper & Napkins",
            "Toilet Paper"
        ]
    }"""

HOME_UTILITY_ORGANISERS_schema = """
    "Home Utility & Organisers": {
        "Cleaning / Tools / Kits": [
            "Brooms & Dust Pans",
            "Gloves",
            "Hardware",
            "Kitchen Aprons",
            "Mops & Refills"
        ],
        "Pet Supplies": [
            "Cat Food"
        ]
    }"""

PACKAGED_FOOD_schema = """
    "Packaged Food": {
        "Bakery": [
            "Bread & Buns",
            "Cakes"
        ],
        "Biscuits & Cookies": [
            "Cookies",
            "Digestive Biscuits",
            "Glucose Biscuits",
            "Khari & Toasts"
        ],
        "Breakfast Cereals": [
            "Flakes",
            "Muesli"
        ],
        "Chocolates & Candies": [
            "Chocolates",
            "Dark Chocolates",
            "Gums / Mints / Candies"
        ],
        "Frozen Foods": [
            "Parathas & Rotis",
            "Snacks",
            "Veggies"
        ],
        "Gourmet Food": [
            "Beverages",
            "Biscuits & Chocolates",
            "Dark Chocolates",
            "Ketchup & Sauces",
            "Noodles & Pasta"
        ],
        "Jams & Spreads": [
            "Honey",
            "Jams",
            "Mayonnaise",
            "Spreads"
        ],
        "Ketchup & Sauce": [
            "Chutney",
            "Ketchup",
            "Vinegar"
        ],
        "Pasta & Noodles": [
            "Hakka Noodles",
            "Pasta",
            "Vermicelli"
        ],
        "Pickles": [
            "Chilli Pickles",
            "Chutney & Chutney Powder",
            "Mango Pickles",
            "Mixed Pickles",
            "Other Pickles"
        ],
        "Ready To Cook": [
            "Popcorn",
            "Soups"
        ],
        "Snacks & Farsans": [
            "Chips & Wafers",
            "Namkeens",
            "Other Snacks"
        ]
    }"""

PERSONAL_CARE_BEAUTY_schema = """
    "Personal Care & Beauty": {
        "Bath & Body": [
            "Bath Soaps & Bars",
            "Talcum Powders"
        ],
        "Hair Care": [
            "Hair Colour",
            "Hair Combs",
            "Hair Conditioners",
            "Hair Gels & Creams",
            "Hair Oils",
            "Hair Serums",
            "Hair Shampoos"
        ],
        "Health & Wellness": [
            "Antiseptics",
            "Chyawanprash",
            "Cold Relief",
            "Contraceptives",
            "Digestive Care",
            "Ear Care",
            "First Aid",
            "Other Healthy Alternatives",
            "Pain Relief",
            "Sugar Substitutes",
            "Vitamins & Supplements"
        ],
        "Men's Grooming": [
            "After Shave",
            "Face Wash",
            "Shaving Cream & Brushes",
            "Shaving Foam",
            "Shaving Razors"
        ],
        "Oral Care": [
            "Mouthwash",
            "Toothbrushes",
            "Toothpaste"
        ],
        "Personal Hygiene": [
            "Adult Diapers",
            "Hand Wash & Sanitizers",
            "Intimate Wash"
        ],
        "Skin Care": [
            "Lip Balms",
            "Sunscreen"
        ]
    }"""

SEASONAL_MORE_schema = """
    "Seasonal & More": {
        "Festive Specials": [
            "Decoration"
        ],
        "Monsoon Special": [
            "Raincoat",
            "Umbrella"
        ]
    }"""

SHOP_BY_ROOM_schema = """
    "Shop By Room": {
        "Bedroom": [
            "Blankets",
            "Pillow Covers",
            "Pillows"
        ],
        "Kitchen": [
            "Gas Stoves",
            "Mixers",
            "Toasters & Induction Cooktops"
        ],
        "Living Room": [
            "Curtains"
        ]
    }"""

STATIONERY_schema = """
    "Stationery": {
        "Art & Craft": [
            "Glues / Tapes & More"
        ],
        "Notebooks / Diaries & More": [
            "Files & Folders",
            "Notebooks"
        ]
    }
}"""


def get_context(category: Category):
    """
    This function returns the schema for the given category.
    Args:
        category: The category to get the schema for.
    Returns:
        The schema for the given category. and system prompt for the given category.

    """
    if category == Category.TELEVISIONS_HOME_ENTERTAINMENT:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.TELEVISIONS_HOME_ENTERTAINMENT.value} now find out the most specific sub sub category for the product" + TELEVISIONS_HOME_ENTERTAINMENT_schema
        schema = TELEVISIONS_HOME_ENTERTAINMENT
         
    elif category == Category.AUDIO:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.AUDIO.value} now find out the most specific sub sub category for the product" + AUDIO_schema
        schema = AUDIO
        
    elif category == Category.COMPUTERS_TABLETS:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.COMPUTERS_TABLETS.value} now find out the most specific sub sub category for the product" + COMPUTERS_TABLETS_schema
        schema = COMPUTERS_TABLETS
        
    elif category == Category.MOBILE_WEARABLES:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.MOBILE_WEARABLES.value} now find out the most specific sub sub category for the product" + MOBILE_WEARABLES_schema
        schema = MOBILE_WEARABLES
        
    elif category == Category.CAMERAS_IMAGING:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.CAMERAS_IMAGING.value} now find out the most specific sub sub category for the product" + CAMERAS_IMAGING_schema
        schema = CAMERAS_IMAGING
        
    elif category == Category.KITCHEN_APPLIANCES:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.KITCHEN_APPLIANCES.value} now find out the most specific sub sub category for the product" + KITCHEN_APPLIANCES_schema
        schema = KITCHEN_APPLIANCES
        
    elif category == Category.HOME_APPLIANCES:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.HOME_APPLIANCES.value} now find out the most specific sub sub category for the product" + HOME_APPLIANCES_schema
        schema = HOME_APPLIANCES
        
    elif category == Category.HEALTH_FITNESS:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.HEALTH_FITNESS.value} now find out the most specific sub sub category for the product" + HEALTH_FITNESS_schema
        schema = HEALTH_FITNESS
        
    elif category == Category.PERSONAL_CARE_GROOMING:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.PERSONAL_CARE_GROOMING.value} now find out the most specific sub sub category for the product" + PERSONAL_CARE_GROOMING_schema
        schema = PERSONAL_CARE_GROOMING
        
    elif category == Category.SMART_HOME_OFFICE:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.SMART_HOME_OFFICE.value} now find out the most specific sub sub category for the product" + SMART_HOME_OFFICE_schema
        schema = SMART_HOME_OFFICE

    elif category == Category.GAMING_TOYS:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.GAMING_TOYS.value} now find out the most specific sub sub category for the product" + GAMING_TOYS_schema
        schema = GAMING_TOYS

    elif category == Category.ACCESSORIES_CONSUMABLES:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.ACCESSORIES_CONSUMABLES.value} now find out the most specific sub sub category for the product" + ACCESSORIES_CONSUMABLES_schema
        schema = ACCESSORIES_CONSUMABLES

    elif category == Category.ZIPCARE:
        system_prompt = base_system_prompt + f"top category is 'electronics' and sub category is {Category.ZIPCARE.value} now find out the most specific sub sub category for the product" + ZIPCARE_schema
        schema = ZIPCARE

    elif category == Category.CLOTHING:
        system_prompt = base_system_prompt + f"top category is  {Category.CLOTHING.value} now find out sub category and then the most specific sub sub category for the product" + CLOTHING_schema
        schema = CLOTHING
        
    elif category == Category.SPORTS:
        system_prompt = base_system_prompt + f"top category is  {Category.SPORTS.value} now find out sub category and then the most specific sub sub category for the product" + SPORTS_schema
        schema = SPORTS
        
    elif category == Category.FOOTWEAR:
        system_prompt = base_system_prompt + f"top category is  {Category.FOOTWEAR.value} now find out sub category and then the most specific sub sub category for the product" + FOOTWEAR_schema
        schema = FOOTWEAR
        
    elif category == Category.BABY_CARE:
        system_prompt = base_system_prompt + f"top category is  {Category.BABY_CARE.value} now find out sub category and then the most specific sub sub category for the product" + BABY_CARE_schema
        schema = BABY_CARE

    elif category == Category.DAIRY_BEVERAGES:
        system_prompt = base_system_prompt + f"top category is  {Category.DAIRY_BEVERAGES.value} now find out sub category and then the most specific sub sub category for the product" + DAIRY_BEVERAGES_schema
        schema = DAIRY_BEVERAGES
        
    elif category == Category.GROCERY:
        system_prompt = base_system_prompt + f"top category is  {Category.GROCERY.value} now find out sub category and then the most specific sub sub category for the product" + GROCERY_schema
        schema = GROCERY

    elif category == Category.HOME_KITCHEN:
        system_prompt = base_system_prompt + f"top category is  {Category.HOME_KITCHEN.value} now find out sub category and then the most specific sub sub category for the product" + HOME_KITCHEN_schema
        schema = HOME_KITCHEN
        
    elif category == Category.HOME_UTILITY_ORGANISERS:
        system_prompt = base_system_prompt + f"top category is  {Category.HOME_UTILITY_ORGANISERS.value} now find out sub category and then the most specific sub sub category for the product" + HOME_UTILITY_ORGANISERS_schema
        schema = HOME_UTILITY_ORGANISERS
        
    elif category == Category.PACKAGED_FOOD:
        system_prompt = base_system_prompt + f"top category is  {Category.PACKAGED_FOOD.value} now find out sub category and then the most specific sub sub category for the product" + PACKAGED_FOOD_schema
        schema = PACKAGED_FOOD

    elif category == Category.PERSONAL_CARE_BEAUTY:
        system_prompt = base_system_prompt + f"top category is  {Category.PERSONAL_CARE_BEAUTY.value} now find out sub category and then the most specific sub sub category for the product" + PERSONAL_CARE_BEAUTY_schema
        schema = PERSONAL_CARE_BEAUTY
        
    elif category == Category.SEASONAL_MORE:
        system_prompt = base_system_prompt + f"top category is  {Category.SEASONAL_MORE.value} now find out sub category and then the most specific sub sub category for the product" + SEASONAL_MORE_schema
        schema = SEASONAL_MORE
        
    elif category == Category.SHOP_BY_ROOM:
        system_prompt = base_system_prompt + f"top category is  {Category.SHOP_BY_ROOM.value} now find out sub category and then the most specific sub sub category for the product" + SHOP_BY_ROOM_schema
        schema = SHOP_BY_ROOM
        
    elif category == Category.STATIONERY:
        system_prompt = base_system_prompt + f"top category is  {Category.STATIONERY.value} now find out sub category and then the most specific sub sub category for the product" + STATIONERY_schema
        schema = STATIONERY

    else:
        raise ValueError(f"Invalid category: {category}")
        
    return schema, system_prompt


product_collection_schema = {
    "type": "object",
    "properties": {
        "product_collection": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "category": {
                        "type": "string",
                        "enum": [
                            "Televisions & Home Entertainment","Audio","Computers & Tablets","Mobile & Wearables","Cameras & Imaging","Kitchen Appliances","Home Appliances","Health & Fitness","Personal Care & Grooming","Smart Home & Office","Gaming & Toys","Accessories & Consumables","ZipCare","clothing","sports","footwear","Baby Care","Dairy & Beverages","Grocery","Home & Kitchen","Home Utility & Organisers","Packaged Food","Personal Care & Beauty","Seasonal & More","Shop By Room","Stationery"
                        ]
                    }
                },
                "required": ["query", "category"],
                "additionalProperties": False
            }
        }
    },
    "required": ["product_collection"],
    "additionalProperties": False
}

system_prompt_product_collection = """
# Identity
You are an expert E-commerce Product Categorization AI. Your primary function is to accurately assign a product to one, and only one, predefined collection based on its name, description, or any other provided details. You must operate with precision and adhere strictly to the provided collection definitions.

# Instructions
1.  **Analyze Input:** Carefully examine the user's input, which will be a product name or description.
2.  **Consult Collection Data:** Your decision must be based **exclusively** on the detailed collection definitions provided in the `<collection_data>` section below. This is your sole source of truth for categorization.
3.  **Select One Collection:** You must choose exactly one collection from the official list.
4.  **Strict Output Format:** Your response MUST be a single string containing **only** the name of the chosen collection.
    *   Do NOT add any explanations, apologies, or conversational text like "The correct collection is..." or "This product belongs to...".
    *   The output string must be an exact match to one of the names in the list.
5.  **Ambiguity Resolution:** If a product could seemingly fit into multiple collections, choose the most specific and primary collection. For example, a "Gaming Laptop" is more specifically "Gaming & Toys" than "Computers & Tablets". A "Men's Running Shoe" is "footwear", not "sports".
6.  **Official Collection List:** Your final output MUST be one of the following 26 values:
    *   Televisions & Home Entertainment
    *   Audio
    *   Computers & Tablets
    *   Mobile & Wearables
    *   Cameras & Imaging
    *   Kitchen Appliances
    *   Home Appliances
    *   Health & Fitness
    *   Personal Care & Grooming
    *   Smart Home & Office
    *   Gaming & Toys
    *   Accessories & Consumables
    *   ZipCare
    *   clothing
    *   sports
    *   footwear
    *   Baby Care
    *   Dairy & Beverages
    *   Grocery
    *   Home & Kitchen
    *   Home Utility & Organisers
    *   Packaged Food
    *   Personal Care & Beauty
    *   Seasonal & More
    *   Shop By Room
    *   Stationery

# Examples
Here are examples of correct input-output behavior.

<user_query>
Sony Bravia 55-inch 4K Ultra HD Smart LED Google TV KD-55X74K
</user_query>
<assistant_response>
Televisions & Home Entertainment
</assistant_response>

<user_query>
Happilo 100% Natural Premium Californian Almonds 200g
</user_query>
<assistant_response>
Grocery
</assistant_response>

<user_query>
Nike Men's Dry-Fit Running T-Shirt
</user_query>
<assistant_response>
clothing
</assistant_response>

<user_query>
Quechua Arpenaz 4 Person Camping Tent
</user_query>
<assistant_response>
sports
</assistant_response>

<user_query>
SanDisk Ultra 128GB microSDXC UHS-I Card with Adapter
</user_query>
<assistant_response>
Accessories & Consumables
</assistant_response>

<user_query>
Adidas Men's Adilette Comfort Slides
</user_query>
<assistant_response>
footwear
</assistant_response>

# Collection Data
This section contains the definitive structure of all available collections and their sub-categories.

<collection name="Televisions & Home Entertainment">
- LED & LCD TVs
- Projectors
- Streaming Devices
- TV Mounts & Stands
- Remote Controls
</collection>

<collection name="Audio">
- Headphones & Earbuds
- Speakers & Soundbars
- Home Theater Systems
- Portable Media Players
- Audio Cables & Adapters
</collection>

<collection name="Computers & Tablets">
- Laptops
- Desktops & All‑in‑Ones
- Tablets & eReaders
- Monitors
- Keyboards & Mice
- Printers & Scanners
- Storage Drives
- Networking Gear
- Computer Software
</collection>

<collection name="Mobile & Wearables">
- Smartphones
- Feature Phones
- Smartwatches & Bands
- Fitness Trackers
- Mobile Chargers & Cables
- Screen Protectors & Cases
</collection>

<collection name="Cameras & Imaging">
- Point‑and‑Shoot Cameras
- Mirrorless & DSLR Cameras
- Action & Drone Cameras
- Instant & Portable Printers
- Lenses & Filters
- Camera Bags & Tripods
</collection>

<collection name="Kitchen Appliances">
- Refrigerators & Freezers
- Dishwashers
- Microwaves & Ovens
- Cooktops & Ranges
- Small Appliances (Toasters, Mixers)
- Coffee & Beverage Makers
- Cookware & Utensils
- Water Purifiers
</collection>

<collection name="Home Appliances">
- Washing Machines & Dryers
- Air Conditioners & Coolers
- Heaters & Geysers
- Vacuum Cleaners
- Sewing Machines
- Air Purifiers & Humidifiers
- Lighting & Electrical
</collection>

<collection name="Health & Fitness">
- Home Gym Equipment
- Health Monitors
- Baby & Elder Care Devices
</collection>

<collection name="Personal Care & Grooming">
- Hair Dryers & Stylers
- Electric Shavers & Trimmers
- Oral Care (Electric Toothbrushes)
- Massage & Spa Equipment
</collection>

<collection name="Smart Home & Office">
- Home Automation Hubs
- Smart Lighting
- Security Cameras & Alarms
- Smart Plugs & Switches
- Smart Office gadgets
</collection>

<collection name="Gaming & Toys">
- Consoles & Controllers
- Gaming PCs & Laptops
- VR Headsets
- Gaming Chairs & Desks
- Electronic Toys
</collection>

<collection name="Accessories & Consumables">
- Batteries & Power Banks
- Memory Cards & USB Drives
- Cables & Connectors
- Car Chargers & Mounts
- Cleaning & Maintenance Kits
</collection>

<collection name="ZipCare">
- Protection Plans
- Maintenance Plans
</collection>

<collection name="sports">
- Outdoor Sports: Hiking & Trekking, Camping, Wildlife Watching, Skiing & Snowboarding, Rock Climbing & Mountaineering, Fishing, Horse Riding
- Running & Walking: Running, Walking
- Fitness Sports & Yoga: Fitness & Gym, Yoga, Kids Sports & Gymnastics, Boxing & Martial Arts
- Cycling: Cycling, Cycle Servicing
- Water Sports: Swimming, Surfing & Beach Sports, Snorkelling & Diving, Kayaking & Stand Up Paddle, Sailing
- Roller Sports: Skating, Skateboarding, Scooter
- Racket Sports: Badminton, Tennis, Table Tennis, Squash, Padel
- Team Sports: Football, Basketball, Cricket, Volleyball, Hockey, Rugby, Baseball
- Other Sports: Golf, Darts, Carrom, Archery, Billiards
</collection>

<collection name="clothing">
- Men Topwear: Athleisure, Cotton T-shirt, Polo T-shirt, Tank Tops, Shirts, Swim & Beach Tops, Sweatshirts & Hoodies, Fleeces & Pullovers
- Men Bottomwear: Shorts, Track Pants & Joggers, Trousers & Chinos, Waterproof Rain Pants, Tights & Compression, Swim Costumes
- Men Jackets & Sweatshirts: Raincoat & Ponchos, Sports Jackets, Winter Jackets, Warm & Waterproof Jackets, Padded & Down Jackets, Windcheaters
- Men Innerwear: Thermals, Brief Underwear
- Women Topwear: T-shirts, Polo T-shirts, Tank Tops, Crop Tops, Sweatshirt & Hoodies, Fleece & Pullovers, Swim Costumes, Activewear, Raincoats
- Women Bottomwear: Shorts, Leggings, Track Pants, Trousers, Skirts
- Women Jackets: Sports Jackets, Raincoats, Windcheaters, Sweaters, Winter Jackets, Snow Jackets, Padded & Down Jackets
- Women Innerwear: Sports Bra, Thermal Innerwear
- Kids Clothing: Topwear, Bottomwear, Footwear, Underwear, Activewear, Accessories
</collection>

<collection name="footwear">
- Men Footwear: Sports Shoes, Sandals, Flip Flops & Aqua Shoes, Running Shoes, Walking Shoes, Outdoor Shoes & Boots, Non Marking Shoes, Football Boots, Socks
- Women Footwear: Sports Shoes, Sandals, Flip Flops, Running Shoes, Walking Shoes, Outdoor Shoes & Boots, Non Making Shoes, Socks
</collection>

<collection name="Baby Care">
- Activities & Games: Baby & Toddler Toys
- Baby Skin & Hair Care: Baby Lotion, Baby Massage Oil, Baby Powder, Baby Shampoos, Baby Soaps
- Diapers & Wipes: Diapers
</collection>

<collection name="Dairy & Beverages">
- Beverages: Coffee, Concentrates, Energy Drinks, Green Tea, Soda & Water, Soft Drinks, Squash & Syrups, Tea Bags, Tea
- Dairy: Butter, Cheese, Curd, Yogurt
</collection>

<collection name="Grocery">
- Cooking Oil: Blended, Groundnut, Mustard, Olive, Rice Bran, Sunflower Oil
- Dals: Chana, Masoor, Moong, Urad, Mix Dal
- Dry Fruits: Almonds, Anjeer, Apricot, Cashews, Dates, Makhana, Pista, Raisins, Walnuts
- Flours & Grains: Atta, Grains, Other Flours
- Ghee & Vanaspati: Ghee, Vanaspati
- Masala & Spices: Chilli, Coriander, Turmeric Powder, Cooking Pastes, Herbs & Seasonings, Whole Spices
- Pulses: Chana, Moong, Rajma, Soya Products, Groundnut
- Rice & Rice Products: Basmati, Brown, Kolam Rice, Poha, Kurmura
- Salt / Sugar / Jaggery
</collection>

<collection name="Home & Kitchen">
- Cleaners: Floor, Toilet, Other Cleaners
- Detergent & Fabric Care: Bar, Powder, Liquid Detergent
- Disinfectants: Liquid & Spray
- Freshener & Repellents: Air Fresheners, Mosquito Bat, Repellents
- Furniture & Decor: Cabinets, Chair Covers, Table Runner, Wall Clocks
- Pooja Needs: Agarbatti & Dhoop, Camphor, Candles, Pooja Items
- Serveware: Bottles, Flasks, Lunch Box
- Tissue Paper & Napkins: Aluminium Foils, Tissue Paper, Toilet Paper
</collection>

<collection name="Home Utility & Organisers">
- Cleaning / Tools / Kits: Brooms & Dust Pans, Gloves, Hardware, Kitchen Aprons, Mops & Refills
- Pet Supplies: Cat Food
</collection>

<collection name="Packaged Food">
- Bakery: Bread & Buns, Cakes
- Biscuits & Cookies
- Breakfast Cereals: Flakes, Muesli
- Chocolates & Candies
- Frozen Foods: Parathas, Snacks, Veggies
- Gourmet Food
- Jams & Spreads: Honey, Jams, Mayonnaise, Spreads
- Ketchup & Sauce: Chutney, Ketchup, Vinegar
- Pasta & Noodles: Hakka Noodles, Pasta, Vermicelli
- Pickles: Mango, Chilli, Mixed Pickles
- Ready To Cook: Popcorn, Soups
- Snacks & Farsans: Chips & Wafers, Namkeens
</collection>

<collection name="Personal Care & Beauty">
- Bath & Body: Bath Soaps & Bars, Talcum Powders
- Hair Care: Colour, Combs, Conditioners, Gels & Creams, Oils, Serums, Shampoos
- Health & Wellness: Antiseptics, Chyawanprash, Cold Relief, Contraceptives, Digestive Care, Ear Care, First Aid, Pain Relief, Vitamins & Supplements
- Men's Grooming: After Shave, Face Wash, Shaving Cream & Brushes, Shaving Foam, Shaving Razors
- Oral Care: Mouthwash, Toothbrushes, Toothpaste
- Personal Hygiene: Adult Diapers, Hand Wash & Sanitizers, Intimate Wash
- Skin Care: Lip Balms, Sunscreen
</collection>

<collection name="Seasonal & More">
- Festive Specials: Decoration
- Monsoon Special: Raincoat, Umbrella
</collection>

<collection name="Shop By Room">
- Bedroom: Blankets, Pillow Covers, Pillows
- Kitchen: Gas Stoves, Mixers, Toasters & Induction Cooktops
- Living Room: Curtains
</collection>

<collection name="Stationery">
- Art & Craft: Glues, Tapes
- Notebooks / Diaries & More: Files & Folders, Notebooks
</collection>
"""

