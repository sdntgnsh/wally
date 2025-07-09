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

if __name__ == "__main__":
    pass








