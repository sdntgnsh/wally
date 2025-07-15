import json
from qdrant_client import QdrantClient, models
from .schema import Category, SearchOutput, Product, product_collection_schema, system_prompt_product_collection
from openai import OpenAI
from dotenv import load_dotenv
import os
import logging
import requests
from cerebras.cloud.sdk import Cerebras

logger = logging.getLogger(__name__)

def get_nebius_client():
    """
    Establishes a connection to the Nebius API.

    Uses the dotenv library to load environment variables from a .env file.
    The Nebius client is initialized using the NEBIUS_API_KEY_1 environment variable.

    Returns:
        OpenAI: An instance of the Nebius client.
    """
    load_dotenv(override=True)
    client = OpenAI(
        base_url="https://api.studio.nebius.com/v1/",
        api_key=os.getenv(f"NEBIUS_API_KEY_1")
    )
    return client

def get_embeddings(input):
    """
    Requests an embedding from the Nebius API for the given input.

    The input can be a string or a list of strings. If a list is provided, the
    embedding is computed for each string in the list and an array of embeddings
    is returned.

    Returns:
        list[float]: The embedding vector as a list of floats.
    """
    logger.info("Embedding request initiated")
    client = get_nebius_client()
    response = client.embeddings.create(
        model="Qwen/Qwen3-Embedding-8B",
        input=input
    )
    logger.info("Embedding request completed")
    return response.data[0].embedding


def get_qdrant_client():
    """
    Establishes a connection to the Qdrant vector database.

    Uses the dotenv library to load environment variables from a .env file.
    The Qdrant client is initialized using the QDRANT_ENDPOINT_URI and
    QDRANT_API_KEY environment variables.

    Returns:
        QdrantClient: An instance of the Qdrant client.
    """
    load_dotenv(override=True)
    client = QdrantClient(
        url=os.getenv("QDRANT_ENDPOINT_URI"),
        api_key=os.getenv("QDRANT_API_KEY")
    )
    return client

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


def search_qdrant(query_vector: list[float], category: Category, number_of_results:int = 15):
    
    """
    Search for points in a Qdrant collection based on a query vector and category.

    Args:
        query_vector (list[float]): The vector representing the query.
        category (Category): The category of the collection to search within.

    Returns:
        list[models.PointStruct]: A list of points that match the query.
    """

    client = get_qdrant_client()
    
    QueryResponse = client.query_points(
        collection_name=category.value,
        query=query_vector,
        limit=number_of_results
    )
    return QueryResponse.points

def rerank_results(query: str, results: list[models.PointStruct]):
    
    """
    Re-rank search results using the DeepInfra reranker API.
    
    :param query: The search query
    :param results: The search results as returned by Qdrant
    :return: The re-ranked search results
    """
    data = []
    for result in results:
        data.append({
            "id": result.id,
            "document": (
                " name: " + result.payload["name"] + " " +
                (
                    "short_description: " + result.payload["short_description"]
                    if "short_description" in result.payload
                    else "description: " + result.payload["description"]
                )
            ),
        })

    # Prepare the deepinfra reranker input
    documents = [item["document"] for item in data]
    # The reranker expects the number of queries to equal the number of documents.
    queries = [query] * len(documents)

    # Guard clause – if nothing to rerank, simply return the original results
    if not documents:
        return results

    load_dotenv(override=True)
    api_key = os.getenv("DEEPINFRA_API_KEY")
    if not api_key:
        logger.warning("DEEPINFRA_API_KEY not set – skipping rerank and returning original ordering")
        return results

    headers = {
        "Authorization": f"bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "queries": queries,
        "documents": documents,
        "instruction": "Given a web search query, retrieve relevant passages that answer the query",
    }

    try:
        logger.info("Calling DeepInfra reranker for %d documents", len(documents))
        response = requests.post(
            "https://api.deepinfra.com/v1/inference/Qwen/Qwen3-Reranker-8B",
            headers=headers,
            json=payload,
            timeout=30,
        )
        response.raise_for_status()
        scores = response.json().get("scores", [])

        if len(scores) != len(results):
            logger.warning("Reranker returned %d scores for %d documents – using original order", len(scores), len(results))
            return results

        # Attach scores to results and sort
        scored_results = list(zip(scores, results))
        scored_results.sort(key=lambda x: x[0], reverse=True)  # higher score = more relevant
        reranked_results = [r for _, r in scored_results]
        return reranked_results
    except Exception as e:
        logger.exception("Reranking failed – returning original ordering: %s", e)
        return results


def search_product(query: str , number_of_results:int = 15) -> dict[str, list[dict]]:
    """Search for a product.

    Args:
        query: Free-form text describing the desired product.
        category: Category name as defined in :class:`schema.Category` (for
            example, "Televisions & Home Entertainment").

    Returns:
        SearchOutput: A Pydantic model containing the list of matching
        products.
    """

    # Validate and coerce the category string to the ``Category`` enum.
    try:
        category_enum = Category(get_product_collection([query]))
    except ValueError as exc:
        valid = ", ".join(c.value for c in Category)
        raise ValueError(
            f"Unsupported category . Valid options: {valid}."
        ) from exc

    query_vector = get_embeddings(query)
    results = search_qdrant(query_vector, category_enum,number_of_results)

    # Rerank results for improved relevance.
    results = rerank_results(query, results)

    # Format for consumer usage and wrap inside the response schema.
    formatted_results= format_results(results)
    
    return {"type": "product", "data": formatted_results}

def format_results(results: list[models.PointStruct]) -> list[dict]:
    """Convert raw Qdrant results to :class:`schema.Product` instances."""

    formatted: list[dict] = []
    for result in results:
        try:
            payload = result.payload

            product_dict: dict[str, object] = {
                "id": str(result.id),
                "name": payload.get("name"),
                "image": payload.get("image"),
                "description": payload.get("description"),
                "short_description": (
                    payload.get("short_description")
                    if "short_description" in payload
                    else f"description: {payload.get('description', '')}"
                ),
                "url": payload.get("url"),
                "selling_price": payload.get("selling_price"),
                "mrp": payload.get("mrp"),
                "discount": payload.get("discount"),
                "main_category": payload.get("main_category"),
                "sub_category": payload.get("sub_category"),
                "sub_sub_category": payload.get("sub_sub_category"),
            }

            formatted.append(product_dict)
        except Exception as exc:  # pragma: no cover
            logger.exception(
                "Failed to format result %s: %s",
                getattr(result, "id", "unknown"),
                exc,
            )

    return formatted

def get_product_details_by_id(product_ids: list[str], category: str) -> Product:
    """
    Get the details of a product from the Qdrant database.

    Args:
        product_id: The ID of the product to get the details of.
        category: The category of the product.

    Returns:
        Product: A Pydantic model containing the details of the product.
    """
    # Validate and coerce the category string to the ``Category`` enum.
    try:
        category_enum = Category(category)
    except ValueError as exc:
        valid = ", ".join(c.value for c in Category)
        raise ValueError(
            f"Unsupported category '{category}'. Valid options: {valid}."
        ) from exc

    client = get_qdrant_client()
    results = []
    for product_id in product_ids:
        result = client.query_points(
            collection_name=category_enum.value,
            query=product_id
        )
        results.append(result)
    print(results)
    formatted_results = format_results(results)

    return formatted_results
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
    output = completion_create_response.choices[0].message.content
    product_collection = json.loads(output)
    category = product_collection["product_collection"][0]["category"]
    return category

if __name__ == "__main__":
    import time

    # start_time = time.time()
    # output = search_product(
    #     "43 inch samsung full hd tv"
    # )
    # end_time = time.time()

    # print(f"Time taken: {end_time - start_time:.2f} seconds")

    # Convert Product objects to dictionaries for JSON serialization
    output = get_product_details_by_id(["718953b2-e696-4095-b468-a475382b16ea", "12f79977-8e41-47f8-a8dc-a09084ae6db2"], "Grocery")
    print(output)
    # Persist the results for quick inspection.
    with open("results.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4)

