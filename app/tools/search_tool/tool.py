import json
from qdrant_client import QdrantClient, models
from schema import Category, SearchOutput, Product
from openai import OpenAI
from dotenv import load_dotenv
import os
import logging
import requests

logger = logging.getLogger(__name__)

def get_nebius_client():
    load_dotenv(override=True)
    client = OpenAI(
        base_url="https://api.studio.nebius.com/v1/",
        api_key=os.getenv(f"NEBIUS_API_KEY_1")
    )
    return client

def get_embeddings(input):
    logger.info("Embedding request initiated")
    client = get_nebius_client()
    response = client.embeddings.create(
        model="Qwen/Qwen3-Embedding-8B",
        input=input
    )
    logger.info("Embedding request completed")
    return response.data[0].embedding


def get_qdrant_client():
    load_dotenv(override=True)
    client = QdrantClient(
        url=os.getenv("QDRANT_ENDPOINT_URI"),
        api_key=os.getenv("QDRANT_API_KEY")
    )
    return client


def search_qdrant(query_vector: list[float], category: Category):
    """id='4300cd87-574d-407f-bf7c-2ce12c571ff5' 
    version=381 
    score=0.80618167 
    payload = {
                    'name': 'TCL C655 109.22 cm (43 inch) QLED 4K Ultra HD Google TV with AiPQ PRO PROCESSOR_1', 
                    'image': 'https://media-ik.croma.com/prod/https://media.croma.com/image/upload/v1738250068/Croma%20Assets/Entertainment/Television/Images/306516_0_illijz.png', 
                    'url': 'https://www.croma.com/tcl-c655-109-22-cm-43-inch-qled-4k-ultra-hd-google-tv-with-aipq-pro-processor/p/306516', 
                    'selling_price': 27990.0, 
                    'mrp': 39985.71, 
                    'discount': 30, 
                    'description': "Experience Unmatched Visual Brilliance Discover the TCL C655 Series Smart TV, where each viewing session becomes an 
                                    immersive adventure. Featuring a 43-inch QLED 4K Ultra HD Display, get ready for vivid visuals and lifelike colors that
                                    bring every scene to life. Enhanced with Dolby Vision and Dolby Atmos technology, dive into a world of unparalleled 
                                    cinematic realism. Unleash the Power of Quantum Dot Technology With Qnce Enter the realm of exceptional gaming with the TCL C655. Featuring Game Master technology, this TV ensures no tearing, no stuttering, just pure gaming bliss. With a 120Hz Game Accelerator, enjoy a super low latency gaming experience that keeps you ahead of the competition. Select your preferred picture mode from original, FPV, and RPG options, and immerse yourself in gaming like never before. Smart Connectivity and Control Take control of your TCL devices smartly with WiFi-enabled capabilities. Access powerful controls directly from your smartphone, unlocking a new realm of functionality for your home comfort appliances. Whether it's mirroring content with Miracast or hosting video chats via Google Meet, stay connected and in control effortlessly. AMD FreeSync for Smoother Gaming Enjoy smoother gaming sessions with AMD FreeSync technology. Say farewell to screen tearing and stuttering as FreeSync synchronizes the refresh rate of your display with your graphics card, delivering fluid gameplay without interruptions.", 
                    'short_description': "category: ['Televisions & Accessories', 'LED TVs', '4K Ultra HD TVs']; key_features: ['Display: 4K Ultra HD, 3840 x 2160 pixels\\u200b, 60 Hz Refresh Rate', 'Connectivity: 3 HDMI | 1 USB | Wi-Fi', 'Operating System: Google', 'Apps: Netflix, Prime Video, Youtube, Sony Liv', 'Sound: 35 W Speaker, Dolby Atmos', 'USP: Slim & Uni-body, Multiple Eye Care, T-SCREEN PRO']", 
                    'main_category': 'Electronics', 
                    'sub_category': 'Televisions & Home Entertainment', 
                    'sub_sub_category': 'LED & LCD TVs'
                } 
            vector=None 
            shard_key=None 
            order_value=None
    """
    client = get_qdrant_client()
    
    QueryResponse = client.query_points(
        collection_name=category.value,
        query=query_vector,
        limit=100
    )
    return QueryResponse.points

def rerank_results(query: str, results: list[models.PointStruct]):
    """
    curl -X POST \
    -d '{"queries": ["What is the capital of United States of America?"], "documents": ["The capital of USA is Washington DC."]}'  \
    -H "Authorization: bearer 18pZQPwcym78KgR7mbydWAJll0BYtLup"  \
    -H 'Content-Type: application/json'  \
    'https://api.deepinfra.com/v1/inference/Qwen/Qwen3-Reranker-8B'
    {
    "required": [
        "queries",
        "documents"
    ],
    "title": "RerankerIn",
    "type": "object",
    "properties": {
        "queries": {
            "description": "queries to rerank. It should have the same length as documents",
            "items": {
                "type": "string"
            },
            "maxItems": 1024,
            "soft_required": true,
            "title": "Queries",
            "type": "array",
            "example": [
                "What is the capital of United States of America?"
            ]
        },
        "documents": {
            "description": "documents to rerank. It should have the same length as queries",
            "items": {
                "type": "string"
            },
            "maxItems": 1024,
            "soft_required": true,
            "title": "Documents",
            "type": "array",
            "example": [
                "The capital of USA is Washington DC."
            ]
        },
        "instruction": {
            "default": "Given a web search query, retrieve relevant passages that answer the query",
            "description": "Instruction for the reranker model. It will be used to provide additional context or guidance for the reranking task.",
            "maxLength": 2048,
            "title": "Instruction",
            "type": "string"
        },
        "webhook": {
            "description": "The webhook to call when inference is done, by default you will get the output in the response of your inference request",
            "format": "uri",
            "is_base_field": true,
            "maxLength": 2083,
            "minLength": 1,
            "title": "Webhook",
            "type": "string"
        }
    }
}
    {
    "definitions": {
        "InferenceReplyStatus": {
            "properties": {
                "status": {
                    "choices": [
                        "unknown",
                        "queued",
                        "running",
                        "succeeded",
                        "failed"
                    ],
                    "default": "succeeded",
                    "description": "Inference status",
                    "title": "Status",
                    "type": "string"
                },
                "runtime_ms": {
                    "default": 0,
                    "description": "billable runtime in milliseconds",
                    "title": "Runtime Ms",
                    "type": "integer"
                },
                "cost": {
                    "description": "estimated cost billed for the request in USD",
                    "title": "Cost",
                    "type": "number"
                },
                "tokens_generated": {
                    "description": "number of tokens generated",
                    "title": "Tokens Generated",
                    "type": "integer"
                },
                "tokens_input": {
                    "description": "number of input tokens",
                    "title": "Tokens Input",
                    "type": "integer"
                }
            },
            "required": [
                "cost"
            ],
            "title": "InferenceReplyStatus",
            "type": "object"
        }
    },
    "required": [
        "scores",
        "input_tokens"
    ],
    "title": "RerankerOut",
    "type": "object",
    "properties": {
        "scores": {
            "description": "scores for each document",
            "items": {
                "type": "number"
            },
            "title": "Scores",
            "type": "array",
            "example": [
                0.1,
                0.2,
                0.3
            ]
        },
        "input_tokens": {
            "description": "The number of input tokens in the request",
            "title": "Input Tokens",
            "type": "integer",
            "example": 42
        },
        "request_id": {
            "description": "The request id",
            "is_base_field": true,
            "title": "Request Id",
            "type": "string"
        },
        "inference_status": {
            "$ref": "#/definitions/InferenceReplyStatus",
            "description": "Object containing the status of the inference request",
            "is_base_field": true,
            "type": "object",
            "title": "InferenceReplyStatus"
        }
    }
}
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


def search_product(query: str, category: str) -> SearchOutput:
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
        category_enum = Category(category)
    except ValueError as exc:
        valid = ", ".join(c.value for c in Category)
        raise ValueError(
            f"Unsupported category '{category}'. Valid options: {valid}."
        ) from exc

    query_vector = get_embeddings(query)
    results = search_qdrant(query_vector, category_enum)

    # Rerank results for improved relevance.
    results = rerank_results(query, results)

    # Format for consumer usage and wrap inside the response schema.
    formatted_results: list[Product] = format_results(results)
    return SearchOutput(results=formatted_results)

def format_results(results: list[models.PointStruct]) -> list[Product]:
    """Convert raw Qdrant results to :class:`schema.Product` instances."""

    formatted: list[Product] = []
    for result in results:
        try:
            payload = result.payload

            product_dict: dict[str, object] = {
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

            formatted.append(Product(**product_dict))
        except Exception as exc:  # pragma: no cover
            logger.exception(
                "Failed to format result %s: %s",
                getattr(result, "id", "unknown"),
                exc,
            )

    return formatted


if __name__ == "__main__":
    import time

    start_time = time.time()
    output = search_product(
        "43 inch samsung full hd tv", "Televisions & Home Entertainment"
    )
    end_time = time.time()

    print(f"Time taken: {end_time - start_time:.2f} seconds")

    # Persist the results for quick inspection.
    with open("results.json", "w", encoding="utf-8") as f:
        json.dump(output.model_dump(), f, indent=4)

