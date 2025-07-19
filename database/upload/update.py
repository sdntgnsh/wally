from qdrant_client import QdrantClient
from dotenv import load_dotenv
import os



def get_qdrant_client():
    
    load_dotenv(override=True)
    client = QdrantClient(
        url=os.getenv("QDRANT_ENDPOINT_URI"),
        api_key=os.getenv("QDRANT_API_KEY"),
    )
    return client


def update_payload(collection_name, payload, points):
    client = get_qdrant_client()
    client.set_payload(
        collection_name=collection_name,
    payload={
        "property1": "string",
        "property2": "string",
    },
    points=[0, 3, 10],
)
    
def get_all_data(collection_name):
    client = get_qdrant_client()
    return client.scroll(
        collection_name=collection_name,
        scroll_filter=None,
        limit=10000,
        with_payload=True,
        with_vectors=False,
    )