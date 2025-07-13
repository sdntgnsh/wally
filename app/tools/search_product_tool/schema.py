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
    HEALTH_WELLNESS = "Health & Wellness"
    HOME_KITCHEN = "Home & Kitchen"
    HOME_UTILITY_ORGANISERS = "Home Utility & Organisers"
    PACKAGED_FOOD = "Packaged Food"
    PERSONAL_CARE_BEAUTY = "Personal Care & Beauty"
    SEASONAL_MORE = "Seasonal & More"
    SHOP_BY_ROOM = "Shop By Room"
    STATIONERY = "Stationery"


class SearchInput(BaseModel):
    """Schema for product search requests."""

    query: str
    # Accept raw string category values (e.g. "Televisions & Home Entertainment").
    # Validation will coerce to Category when possible, raising a clear error for
    # unsupported categories.
    category: str

    @property
    def category_enum(self) -> Category:
        """Return the validated ``Category`` enum instance.

        Raises:
            ValueError: If the provided category string is not a supported value.
        """
        try:
            return Category(self.category)
        except ValueError as exc:
            raise ValueError(
                f"Unsupported category '{self.category}'. Must be one of: "
                f"{', '.join([c.value for c in Category])}"
            ) from exc

class SearchInputProductId(BaseModel):
    """Schema for product search requests by product ID."""
    product_ids: list[str]
    category: str

    @property
    def category_enum(self) -> Category:
        """Return the validated ``Category`` enum instance.

        Raises:
            ValueError: If the provided category string is not a supported value.
        """
        try:
            return Category(self.category)
        except ValueError as exc:
            raise ValueError(
                f"Unsupported category '{self.category}'. Must be one of: "
                f"{', '.join([c.value for c in Category])}"
            ) from exc

class Product(BaseModel):
    """Schema representing an individual product returned from a search."""

    name: str | None = None
    image: str | None = None
    description: str | None = None
    short_description: str | None = None
    url: str | None = None
    selling_price: float | None = None
    mrp: float | None = None
    discount: float | None = None
    main_category: str | None = None
    sub_category: str | None = None
    sub_sub_category: str | None = None


class SearchOutput(BaseModel):
    """Schema for product search responses."""

    results: list[Product]