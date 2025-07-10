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
        return embedding
    except Exception as e:
        logger.error("Error in getting embeddings for croma | key=%s | error=%s", key, e)
        return None



def get_embeddings_for_decathlon(product:dict ,key:int):
    """
    Gets an embedding for the given Decathlon product.

    :param product: The product dict with a "description" key.
    :param key: The API key to use (1, 2, or 3).
    :returns: The embedding vector as a numpy array, or None if an error occurred.
    """
    text=product["description"]
    try:
        embedding = get_embeddings(text,key)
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

def croma_product_similarity():
    prduct1=""""{
    "name": "oppo Reno 14 Pro 5G (12GB RAM, 512GB, Pearl White)_1",
    "price": "54999",
    "category": [
      "Phones & Wearables",
      "Mobile Phones",
      "Android Phones"
    ],
    "key_features": [
      "Display: 6.83 inches (17.35 cm), AMOLED Flexible, 120 Hz Refresh Rate",
      "Memory: 12GB RAM, 512GB ROM",
      "Processor: MediaTek Dimensity 8450, Octa Core",
      "Camera: 50 MP + 8 MP + 50 MP Triple Rear & 50 MP Front Camera",
      "Battery: 6200 mAh with 80W Flash Charge",
      "USP: AI Editor 2.0, 3.5x Telephoto Upto 120x Zoom, Bluetooth Low Energy"
    ],"""
      
    prduct2="""
   "name": "Redmi 13C 5G (6GB RAM, 128GB, Starlight Black)_1",
     "price": "11299",
    "category": [
      "Phones & Wearables",
      "Mobile Phones",
      "Android Phones"
    ],
    "key_features": [
      "6.74 inches (17.11 cm), Display",
      "Memory: 6GB RAM, 128GB ROM",
      "Processor: Mediatek Helio MT6769Z G85, Octa Core",
      "Camera: 50 MP + 2 MP Dual Rear & 8MP Front Camera",
      "Battery: 5000 mAh",
      "USP: Sleek Design, Android 13 OS",
      """
    query1=" phone with Triple camera"
    query2= " phone with dule camera "
    query3= " phone with 6 gb ram "
    query4= " phone with 10 gb ram "
    query5= " phone with 8 gb ram "
    query6= "phone with fast charging"
    query7=  "phone with high storage"
    query8 = "phone of white color"
    query9 = "phone of black color"

    prduct1embbeding = get_embeddings(prduct1,1)
    prduct2embbeding= get_embeddings(prduct2,1)

    query1e=get_embeddings(query1,1)
    query2e=get_embeddings(query2,1)
    query3e=get_embeddings(query3,1)
    query4e=get_embeddings(query4,1)
    query5e=get_embeddings(query5,1)
    query6e=get_embeddings(query6,1)
    query7e=get_embeddings(query7,1)
    query8e=get_embeddings(query8,1)
    query9e=get_embeddings(query9,1)


    print("QUERY  | PRODUCT 1 | PRODUCT 2 |")
    print("--------------------------------")
    print(f"{query1} | {get_cosine_similarity(query1e, prduct1embbeding)} | {get_cosine_similarity(query1e, prduct2embbeding)} |")
    print(f"{query2} | {get_cosine_similarity(query2e, prduct1embbeding)} | {get_cosine_similarity(query2e, prduct2embbeding)} |")
    print(f"{query3} | {get_cosine_similarity(query3e, prduct1embbeding)} | {get_cosine_similarity(query3e, prduct2embbeding)} |")
    print(f"{query4} | {get_cosine_similarity(query4e, prduct1embbeding)} | {get_cosine_similarity(query4e, prduct2embbeding)} |")
    print(f"{query5} | {get_cosine_similarity(query5e, prduct1embbeding)} | {get_cosine_similarity(query5e, prduct2embbeding)} |")
    print(f"{query6} | {get_cosine_similarity(query6e, prduct1embbeding)} | {get_cosine_similarity(query6e, prduct2embbeding)} |")
    print(f"{query7} | {get_cosine_similarity(query7e, prduct1embbeding)} | {get_cosine_similarity(query7e, prduct2embbeding)} |")
    print(f"{query8} | {get_cosine_similarity(query8e, prduct1embbeding)} | {get_cosine_similarity(query8e, prduct2embbeding)} |")
    print(f"{query9} | {get_cosine_similarity(query9e, prduct1embbeding)} | {get_cosine_similarity(query9e, prduct2embbeding)} |")


if __name__ == "__main__":
    product={
        "name": "nedis Foot Warmer (Detachable Controller, PEFW110CGY, Grey)_1",
        "image": "https://media-ik.croma.com/prod/https://media.croma.com/image/upload/v1636733235/Croma%20Assets/Miscellanous/5K%20SKU_Images/Images/242154_w6pqed.png",
        "url": "https://www.croma.com/nedis-foot-warmer-detachable-controller-pefw110cgy-grey-/p/242154",
        "price": {
            "selling_price": 4154.0,
            "mrp": 4515.22,
            "discount": 8
        },
        "description": "Why Buy  Nedis Foot Warmer Six heat settings for extra comfort Machine washable Auto shut off after 90 minutes Buy Nedis Foot Warmer and give yourself a much needed and relaxing session in the convenience of your home. This electric foot warmer from Nedis has six heat levels, a detachable controller, and a digital display. The 31x25x27 cm warmer's lining is machine washable for your convenience. Thanks to the Nedis Foot Warmer 's price, it can be purchased without hesitation. This electric foot warmer auto shuts off after 90 minutes and offers protection from overheating. So, get clicking and quickly pick the Nedis Foot Warmer online today!",
        "short_description": "category: ['Health & Fitness', 'Health Care Products', 'Other Health Care Products']; key_features: ['Foot Warmer', 'Functions: Helps Pain Relief / Relaxation', 'Detachable Controller', 'Portable', '6 Level Speed Setting', '6 Months Warranty']"
    }

    embedding = get_embeddings_for_decathlon(product,1)
    print(embedding)








