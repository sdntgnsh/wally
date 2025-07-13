"""
based on shopping list make a recommendation for the user
"""


import json
import os
from dotenv import load_dotenv
from cerebras.cloud.sdk import Cerebras
from schema import recommendation_schema, system_prompt_recommendation, ShoppingList , product_collection_schema,system_prompt_product_collection

from search_product_tool.tool import search_product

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

if __name__ == "__main__":
    import time
    start_time = time.time()
    shopping_list=["Haldi (Turmeric)", "Hari Mirch (Green Chilies)", "Jeera (Cumin Seeds)", "Dhania Patta (Coriander Leaves)", "Dahi (Yogurt)"] 

    print(get_product_collection(shopping_list))
    end_time = time.time()
    print(f"Time taken: {end_time - start_time} seconds")