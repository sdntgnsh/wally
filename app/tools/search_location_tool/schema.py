TELEVISIONS_HOME_ENTERTAINMENT = {
    "type": "object",
    "properties": {
        "sub_category": {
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
    "required": ["sub_category"],
    "additionalProperties": False
}

AUDIO={
    "type": "object",
    "properties": {
        "sub_category": {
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
    "required": ["sub_category"],
    "additionalProperties": False
}

COMPUTERS_TABLETS={
    "type": "object",
    "properties": {
        "sub_category": {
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
        "sub_category": {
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
    "required": ["sub_category"],
    "additionalProperties": False
}

CAMERAS_IMAGING={
    "type": "object",
    "properties": {
        "sub_category": {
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
    "required": ["sub_category"],
    "additionalProperties": False
}

KITCHEN_APPLIANCES={
"type": "object",
    "properties": {
        "sub_category": {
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
    "required": ["sub_category"],
    "additionalProperties": False
}

HOME_APPLIANCES={
"type": "object",
    "properties": {
        "sub_category": {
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
    "required": ["sub_category"],
    "additionalProperties": False
}

HEALTH_FITNESS={
    "type": "object",
    "properties": {
        "sub_category": {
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
    "required": ["sub_category"],
    "additionalProperties": False
}

PERSONAL_CARE_GROOMING={
"type": "object",
    "properties": {
        "sub_category": {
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
    "required": ["sub_category"],
    "additionalProperties": False
}

SMART_HOME_OFFICE={
    "type": "object",
    "properties": {
        "sub_category": {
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
    "required": ["sub_category"],
    "additionalProperties": False
}

GAMING_TOYS={
    "type": "object",
    "properties": {
        "sub_category": {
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
    "required": ["sub_category"],
    "additionalProperties": False
}

ACCESSORIES_CONSUMABLES={
    "type": "object",
    "properties": {
        "sub_category": {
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
    "required": ["sub_category"],
    "additionalProperties": False
}

ZIPCARE={
    "type": "object",
    "properties": {
        "sub_category": {
            "type": "string",
            "enum": [
                "Protection Plans",
                "Maintenance Plans"
            ]
        }
    },
    "required": ["sub_category"],
    "additionalProperties": False
}






CLOTHING={
    "type": "object",
    "properties": {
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
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False
}

SPORTS={
    "type": "object",
    "properties": {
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
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}

FOOTWEAR={
    "type": "object",
    "properties": {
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
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}






BABY_CARE={
    "type": "object",
    "properties": {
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
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}

DAIRY_BEVERAGES={
    "type": "object",
    "properties": {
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
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}

HOME_UTILITY_ORGANISERS={
    "type": "object",
    "properties": {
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
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}

PACKAGED_FOOD={
    "type": "object",
    "properties": {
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
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}

PERSONAL_CARE_BEAUTY={
    "type": "object",
    "properties": {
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
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}

SEASONAL_MORE={
    "type": "object",
    "properties": {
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
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}

SHOP_BY_ROOM={
    "type": "object",
    "properties": {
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
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}

STATIONERY={
    "type": "object",
    "properties": {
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
    "required": ["sub_category", "sub_sub_category"],
    "additionalProperties": False

}