"""Registry of backend Python callables that can be exposed to the LLM as
"functions" via the OpenAI function-calling API.

The module provides two public objects:

* ``FUNCTION_DEFINITIONS`` – A list that follows the format expected by
  the ``tools`` parameter in ``ChatCompletion``.  Each entry contains the
  JSON schema describing a single callable.
* ``FUNCTION_CALLABLES`` – A mapping *name -> python function* so that the
  application can easily look up and execute the function requested by the
  model.

The JSON schemas are intentionally **kept minimal** – only the arguments that
are relevant to the language model are exposed.  Optional keyword arguments
like ``max_workers`` (used internally for concurrency) are omitted.
"""

# NOTE: We use *relative* imports because this file lives inside the
# ``app.tools`` package.  This avoids polluting the global module namespace
# and works regardless of whether the project root has been added to
# ``PYTHONPATH``.

from __future__ import annotations

from typing import Callable, Dict, List


from .search_product_tool.schema import Category as _ProductCategoryEnum

from .search_location_tool.schema import Category as _LocationCategoryEnum


def _enum_to_json_schema(enum_cls):
    """Return an OpenAI-compatible JSON schema for an ``enum.Enum`` class."""

    return {
        "type": "string",
        "enum": [member.value for member in enum_cls],
    }


# ---------------------------------------------------------------------------
# JSON schema declarations – they are deliberately *inline* so that the data
# is fully serialisable (no Pydantic models/functions inside).  Keep them in
# sync with the actual function signatures!
# ---------------------------------------------------------------------------


_RUN_RECOMMENDATION_PIPELINE_PARAMS = {
    "type": "object",
    "properties": {
        "shopping_list": {
            "type": "array",
            "description": "Current list of products/items the user intends to buy.",
            "items": {"type": "string"},
        },
        "number_of_results": {
            "type": "integer",
            "description": "How many products to fetch for each recommended item (default 5).",
            "minimum": 1,
            "maximum": 100,
            "default": 5,
        },
    },
    "required": ["shopping_list"],
    "additionalProperties": False,
}


_SEARCH_PRODUCT_PARAMS = {
    "type": "object",
    "properties": {
        "query": {
            "type": "string",
            "description": "Free-form text describing the desired product.",
        },
        "category": {
            **_enum_to_json_schema(_ProductCategoryEnum),
            "description": "The collection/category to constrain the search to.",
        },
        "number_of_results": {
            "type": "integer",
            "description": "Maximum number of products to return (default 100).",
            "minimum": 1,
            "maximum": 100,
            "default": 100,
        },
    },
    "required": ["query", "category"],
    "additionalProperties": False,
}


_GET_PRODUCT_DETAILS_BY_ID_PARAMS = {
    "type": "object",
    "properties": {
        "product_ids": {
            "type": "array",
            "items": {"type": "string"},
            "description": "List of unique product IDs to retrieve.",
        },
        "category": {
            **_enum_to_json_schema(_ProductCategoryEnum),
            "description": "Category/collection of the products.",
        },
    },
    "required": ["product_ids", "category"],
    "additionalProperties": False,
}


_SEARCH_LOCATION_PARAMS = {
    "type": "object",
    "properties": {
        "query": {
            "type": "string",
            "description": "Name of the dish/ingredient for which to fetch the store aisle or placement information.",
        },
        "category": {
            **_enum_to_json_schema(_LocationCategoryEnum),
            "description": "High-level collection so that the model can adjust the context used during retrieval.",
        },
    },
    "required": ["query", "category"],
    "additionalProperties": False,
}


_UPDATE_SHOPPING_LIST_PARAMS = {
    "type": "object",
    "properties": {
        "shopping_list": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Current shopping list prior to the user request.",
        },
        "query": {
            "type": "string",
            "description": "Natural-language request describing what changes to apply to the list.",
        },
    },
    "required": ["shopping_list", "query"],
    "additionalProperties": False,
}


# ---------------------------------------------------------------------------
# Public objects
# ---------------------------------------------------------------------------


FUNCTION_DEFINITIONS: List[dict] = [
    {
        "type": "function",
        "function": {
            "name": "run_recommendation_pipeline",
            "description": (
                "Generate complementary product recommendations based on the user's shopping list "
                "and retrieve detailed information for each recommendation."
            ),
            "parameters": _RUN_RECOMMENDATION_PIPELINE_PARAMS,
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_product",
            "description": "Semantic vector search over the product catalogue.",
            "parameters": _SEARCH_PRODUCT_PARAMS,
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_product_details_by_id",
            "description": "Fetch full product metadata given one or more unique IDs.",
            "parameters": _GET_PRODUCT_DETAILS_BY_ID_PARAMS,
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_location",
            "description": "Return the in-store location/aisle for a requested product or ingredient.",
            "parameters": _SEARCH_LOCATION_PARAMS,
        },
    },
    {
        "type": "function",
        "function": {
            "name": "update_shopping_list",
            "description": "Apply the user's request (add/remove items) to the current shopping list.",
            "parameters": _UPDATE_SHOPPING_LIST_PARAMS,
        },
    },
]

if __name__ == "__main__":
    print(FUNCTION_DEFINITIONS,sep="\n\n")







