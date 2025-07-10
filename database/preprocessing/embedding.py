import os
from openai import OpenAI
from dotenv import load_dotenv
import numpy as np


def get_nebius_client():
    load_dotenv(override=True)
    client = OpenAI(
        base_url="https://api.studio.nebius.com/v1/",
        api_key=os.getenv("NEBIUS_API_KEY")
    )
    return client

def get_embeddings(input):
    client = get_nebius_client()
    response = client.embeddings.create(
        model="Qwen/Qwen3-Embedding-8B",
        input=input
    )
    return response.data[0].embedding



def get_cosine_similarity(embedding1, embedding2):
    return np.dot(embedding1, embedding2) / (np.linalg.norm(embedding1) * np.linalg.norm(embedding2))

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

    prduct1embbeding = get_embeddings(prduct1)
    prduct2embbeding= get_embeddings(prduct2)

    query1e=get_embeddings(query1)
    query2e=get_embeddings(query2)
    query3e=get_embeddings(query3)
    query4e=get_embeddings(query4)
    query5e=get_embeddings(query5)
    query6e=get_embeddings(query6)
    query7e=get_embeddings(query7)
    query8e=get_embeddings(query8)
    query9e=get_embeddings(query9)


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
    croma_product_similarity()








