"""
based on shopping list make a recommendation for the user
"""


import json
import os
from dotenv import load_dotenv
from cerebras.cloud.sdk import Cerebras
from schema import (
    recommendation_schema,
    system_prompt_recommendation,
    ShoppingList,
    product_collection_schema,
    system_prompt_product_collection,
)
from search_product_tool.tool import search_product
from concurrent.futures import ThreadPoolExecutor, as_completed

def get_crebras_client() -> Cerebras:
    
    """
    Establishes a connection to the Cerebras API.

    Utilizes the dotenv library to load environment variables from a .env file.
    The Cerebras client is initialized using the CEREBRAS_API_KEY environment variable.

    Returns:
        Cerebras: An instance of the Cerebras client.
    """

    load_dotenv(override=True)
    cerebras_client = Cerebras(
        api_key=os.getenv("CEREBRAS_API_KEY")
    )
    return cerebras_client



def recommend_product_list(shopping_list:list[str]) -> list[str]:
    """
    This function recommends products based on the current shopping list.
    
    Args:
        shopping_list (list[str]): The current shopping list.
    
    Returns:
        list[str]: The recommendations.
    """
    
    client = get_crebras_client()
    shopping_list_str = "\n".join(shopping_list)
    completion_create_response = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": system_prompt_recommendation
            },
            {
                "role": "user",
                "content": f"<current_list>\n{shopping_list_str}\n</current_list>"
            }           
        ],
        model="qwen-3-235b-a22b",
        response_format={
        "type": "json_schema", 
        "json_schema": {
            "name": "recommendation_schema",
            "strict": True,
            "schema": recommendation_schema
        }
    },
        stream=False,
        max_completion_tokens=40000,
        temperature=1,
        top_p=1,
    )
    
    return completion_create_response.choices[0].message.content

def get_product_collection(product_list:list[str]) :
    """
    This function gets the product collection from the product list.
    {"product_collection": [{"query": "Haldi (Turmeric)", "category": "Grocery"}, {"query": "Hari Mirch (Green Chilies)", "category": "Grocery"}, {"query": "Jeera (Cumin Seeds)", "category": "Grocery"}, {"query": "Dhania Patta (Coriander Leaves)", "category": "Grocery"}, {"query": "Dahi (Yogurt)", "category": "Dairy & Beverages"}]}
    """
    client = get_crebras_client()
    product_list_str = "\n".join(product_list)
    completion_create_response = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": system_prompt_product_collection
            },
            {
                "role": "user",
                "content": f"<product_list>\n{product_list_str}\n</product_list>"
            }           
        ],
        model="qwen-3-235b-a22b",
        response_format={
            "type": "json_schema", 
            "json_schema": {
                "name": "product_collection_schema",
                "strict": True,
                "schema": product_collection_schema
            }
        },
        stream=False,
        max_completion_tokens=40000,
        temperature=1,
        top_p=1,
    )
    
    return completion_create_response.choices[0].message.content

def _search_single_product(item: dict[str, str], number_of_results: int = 5):
    """Helper to safely call ``search_product`` for a single collection item.

    Args:
        item: A mapping with ``query`` and ``category`` keys.
        number_of_results: Max results to retrieve for each query.

    Returns:
        tuple[str, dict | None]: The original query and the JSON-serialisable
        search response (or ``None`` if the search failed).
    """
    query = item.get("query")
    category = item.get("category")

    try:
        output = search_product(query, category, number_of_results)
        # Convert the Pydantic model to a serialisable dict.
        return query, output.model_dump()
    except Exception as exc:  # pragma: no cover – best-effort logging
        # You may want to hook up a proper logger here instead of ``print``.
        print(f"[search_product] Failed for '{query}' ({category}): {exc}")
        return query, None


def search_product_collection_parallel(product_collection_response: str | dict, *, max_workers: int | None = None, number_of_results: int = 100) -> dict[str, dict | None]:
    """Call :pyfunc:`search_product` concurrently for an entire collection.

    The *product_collection_response* is the raw output from
    :func:`get_product_collection`. It can be either the JSON string returned by
    the LLM or the already-parsed Python object. The function submits one
    thread per collection item (bounded by *max_workers*) and aggregates the
    results into a mapping from the original query string to the search
    results.

    Args:
        product_collection_response: The response from ``get_product_collection``
            (string or parsed object).
        max_workers: Optional upper-bound on the number of worker threads. If
            *None*, ``ThreadPoolExecutor`` will choose a sensible default.
        number_of_results: How many products to request per query.

    Returns:
        dict[str, dict | None]: Mapping ``query -> search_result`` where
        *search_result* is the JSON-serialisable form of
        :class:`SearchOutput`. ``None`` indicates the search failed for that
        query.
    """
    # Parse the response into a Python dict.
    if isinstance(product_collection_response, str):
        try:
            product_collection_response = json.loads(product_collection_response)
        except json.JSONDecodeError as exc:
            raise ValueError("product_collection_response must be valid JSON or a dict") from exc

    # Extract the list under the expected key; fall back to the raw value if it
    # already looks like a list.
    if isinstance(product_collection_response, dict):
        product_collection = product_collection_response.get("product_collection", [])
    else:
        product_collection = product_collection_response

    if not isinstance(product_collection, list):
        raise ValueError("Parsed product collection is not a list")

    results: dict[str, dict | None] = {}

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_query = {
            executor.submit(_search_single_product, item, number_of_results): item.get("query")
            for item in product_collection
        }

        for future in as_completed(future_to_query):
            query, output = future.result()
            results[query] = output

    return results


def run_recommendation_pipeline(shopping_list: list[str], *, max_workers: int | None = None, number_of_results: int = 5) -> dict[str, list[dict]]:
    """End-to-end helper: from raw shopping list to consolidated product picks.

    1. Generate complementary *recommendations*.
    2. Classify each recommendation into a **product collection** (category).
    3. Run semantic search in parallel to fetch product candidates.
    4. Select the top (highest-ranked) product **for each recommended item**.

    Args:
        shopping_list: Original user shopping list (free-text items).
        max_workers: Passed to the thread pool in *search_product_collection_parallel*.
        number_of_results: How many products to retrieve for each search (only the
            first result per recommended item is kept).

    Returns:
        dict[str, list[dict]]: ``{"products": [...]}`` where each entry has keys
        ``category`` and ``product`` (the product data as plain dict). **All**
        retrieved products for every recommended item are returned—i.e. if the
        semantic search yields *n* results for an item, the output list will grow
        by *n* elements. No de-duplication across items is performed.
    """
    # Step 1 – Recommend additional items.
    rec_json = recommend_product_list(shopping_list)
    try:
        rec_data = json.loads(rec_json)
        recommended_items: list[str] = rec_data.get("recommendations", [])
    except json.JSONDecodeError as exc:
        raise ValueError("Failed to parse recommendations JSON") from exc

    # No recommendations ⇒ short-circuit.
    if not recommended_items:
        return {"products": []}

    # Step 2 – Map each recommended item to a collection category.
    collection_json = get_product_collection(recommended_items)

    try:
        collection_data = json.loads(collection_json)
        collection_items: list[dict] = collection_data.get("product_collection", [])
    except json.JSONDecodeError as exc:
        raise ValueError("Failed to parse product_collection JSON") from exc

    if not collection_items:
        return {"products": []}

    # Step 3 – Retrieve search results in parallel.
    search_results = search_product_collection_parallel(
        collection_data,
        max_workers=max_workers,
        number_of_results=number_of_results,
    )

    # Step 4 – Pick the top product **for each recommended item** (no de-dup).
    products: list[dict] = []
    for item in collection_items:
        category = item["category"]
        query = item["query"]
        output = search_results.get(query) or {}
        results = output.get("results", []) if isinstance(output, dict) else []

        # Append every fetched product (no de-duplication across items).
        for product in results:
            products.append(
                {
                    "category": category,
                    "product": product,
                }
            )

    return {"type": "recommendation", "data": products}


if __name__ == "__main__":
    import time
    start_time = time.time()
    shopping_list=["Haldi (Turmeric)", "Hari Mirch (Green Chilies)", "Jeera (Cumin Seeds)", "Dhania Patta (Coriander Leaves)", "Dahi (Yogurt)"] 

    final = run_recommendation_pipeline(shopping_list)
    end_time = time.time()
    print(final)
    print(f"Time taken: {end_time - start_time} seconds")