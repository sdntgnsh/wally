import enum
import json
import os
from openai import OpenAI
from dotenv import load_dotenv
from google import genai
from google.genai import types
import os
from openai import OpenAI
from dotenv import load_dotenv
import numpy as np
import logging

# Use root logger config from runner; if not set, default to console.
logger = logging.getLogger(__name__)


def get_nebius_client(key:int):
    load_dotenv(override=True)
    client = OpenAI(
        base_url="https://api.studio.nebius.com/v1/",
        api_key=os.getenv(f"NEBIUS_API_KEY_{key}")
    )
    return client

def get_embeddings(input,key:int):
    logger.info("Embedding request initiated | key=%s", key)
    client = get_nebius_client(key)
    response = client.embeddings.create(
        model="Qwen/Qwen3-Embedding-8B",
        input=input
    )
    logger.info("Embedding request completed | key=%s", key)
    return response.data[0].embedding

def get_cosine_similarity(embedding1, embedding2):
    return np.dot(embedding1, embedding2) / (np.linalg.norm(embedding1) * np.linalg.norm(embedding2))


def get_embeddings_for_croma(product:dict ,key:int):
    text=product["short_description"]
    try:
        embedding = get_embeddings(text,key)
        logger.info("Embedding for croma | key=%s | product=%s", key, product["name"])
        return embedding
    except Exception as e:
        logger.error("Error in getting embeddings for croma | key=%s | error=%s", key, e)
        return None



def get_embeddings_for_decathlon(product:dict ,key:int):
    text=product["description"]
    try:
        embedding = get_embeddings(text,key)
        logger.info("Embedding for decathlon | key=%s | product=%s", key, product["name"])
        return embedding
    except Exception as e:
        logger.error("Error in getting embeddings for decathlon | key=%s | error=%s", key, e)
        return None

def get_embeddings_for_dmart(product:dict ,key:int):
    text=product["name"]
    try:
        embedding = get_embeddings(text,key)
        return embedding
    except Exception as e:
        logger.error("Error in getting embeddings for dmart | key=%s | error=%s", key, e)
        return None


def get_openai_client():
    load_dotenv(override=True)
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    return client

def get_gemini_client(key:int):
    load_dotenv(override=True)
    client = genai.Client(
        api_key=os.getenv(f"GEMINI_API_KEY_{key}")
        )

    return client


def get_product_category(product: any ,type:str,key:int):
    """
    Get the category and vector for a product.
    """
    product.setdefault("category", {})
    product["category"].setdefault("main", None)
    product["category"].setdefault("sub", None)
    product["category"].setdefault("sub_sub", None)
    product.setdefault("vector", None)

    if type == "croma":
        with open(os.path.join("database","preprocessing","output_schema","croma.json"), "r") as f:
            schema = json.load(f)

        with open(os.path.join("database","preprocessing","system_prompt","croma.md"), "r") as f:
            system_prompt = f.read()


    else:
        with open(os.path.join("database","preprocessing","output_schema","decathlon.json"), "r") as f:
            schema = json.load(f)

        with open(os.path.join("database","preprocessing","system_prompt","decathlon.md"), "r") as f:
            system_prompt = f.read()


    user_prompt = f"Product Description: {product['description'] if 'description' in product else 'No description available'} {product['short_description'] if 'short_description' in product else ''}"

    model = "gemini-2.5-flash"

    client = get_gemini_client(key)

    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=user_prompt),
            ],
        ),
    ]

    generate_content_config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=genai.types.Schema(
            type = genai.types.Type.OBJECT,
            properties = schema["properties"]
        ),
        system_instruction=[
            types.Part.from_text(text=system_prompt),
        ],
    )

    response = client.models.generate_content(
        model=model,
        contents=contents,
        config=generate_content_config,
    )

    # -----------------------------------------------------------------------
    # Safely parse the model response. Depending on the Gemini SDK version
    # `response.text` can be either a Python dict (already parsed from JSON)
    # or a raw JSON string. We normalise the value to a dictionary and use
    # `.get()` look-ups so that missing keys do not raise `KeyError`.
    # -----------------------------------------------------------------------
    response_data = response.text
    if isinstance(response_data, str):
        try:
            response_data = json.loads(response_data)
        except json.JSONDecodeError:
            logger.warning(
                "Gemini returned a non-JSON response. Falling back to empty dict | key=%s | response=%s",
                key,
                response_data,
            )
            response_data = {}
    elif response_data is None:
        logger.warning("Gemini returned `None` response | key=%s", key)
        response_data = {}

    # Ensure we are working with a dictionary from this point forward.
    if not isinstance(response_data, dict):
        logger.warning(
            "Unexpected response type from Gemini (expected dict) | key=%s | type=%s",
            key,
            type(response_data),
        )
        response_data = {}

    if type == "croma":
        product["category"]["main"] = "Electronics"
        product["category"]["sub"] = response_data.get("category")
        product["category"]["sub_sub"] = response_data.get("sub_category")
        product["vector"] = get_embeddings_for_croma(product, key)

    else:
        product["category"]["main"] = response_data.get("category")
        product["category"]["sub"] = response_data.get("sub_category")
        product["category"]["sub_sub"] = response_data.get("sub_sub_category")
        product["vector"] = get_embeddings_for_decathlon(product, key)

    return product

def get_product_category_for_dmart(product: any ,type:str,key:int):
    """
    Get the  vector for a product.
    """
    
    product.setdefault("vector", None)

    
    
    product["vector"] = get_embeddings_for_dmart(product, key)
   
    return product

def reamining_croma_products():
    pass

if __name__ == "__main__":
    with open(os.path.join("database","data","products","croma.json"), "r") as f:
        products = json.load(f)
    for product in products:
        category = get_product_category(product, "croma",1)
        print(category)
        break
        