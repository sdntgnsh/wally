"""
this tool updates shopping list according to the current shopping list and input query
"""

import json
import os
from dotenv import load_dotenv
from cerebras.cloud.sdk import Cerebras
from .schema import shopping_list_schema, system_prompt, ShoppingListInput, ShoppingListOutput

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



def update_shopping_list(shopping_list:list[str], query:str) -> list[str]:
    """
    This function updates the shopping list according to the current shopping list and input query.
    
    Args:
        shopping_list (list[str]): The current shopping list.
        query (str): The query to update the shopping list with.
    
    Returns:
        list[str]: The new shopping list.
    """
    
    client = get_crebras_client()
    shopping_list_str = "\n".join(shopping_list)
    query_str = "\n".join(query)
    completion_create_response = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": f"<current_list>\n{shopping_list_str}\n</current_list>\n<user_query>\n{query_str}\n</user_query>"
            }           
        ],
        model="qwen-3-235b-a22b",
        response_format={
        "type": "json_schema", 
        "json_schema": {
            "name": "shopping_list_schema",
            "strict": True,
            "schema": shopping_list_schema
        }
    },
        stream=False,
        max_completion_tokens=40000,
        temperature=1,
        top_p=1,
    )
    
    return {"type": "shopping_list", "data": completion_create_response.choices[0].message.content}


def add_product_to_shopping_list(input: ShoppingListInput) -> ShoppingListOutput:
    """
    Adds a product to the shopping list based on the provided input.

    Args:
        input (ShoppingListInput): An instance of ShoppingListInput containing
            the current shopping list and the user query specifying the items
            to be added.

    Returns:
        ShoppingListOutput: An instance of ShoppingListOutput containing the
        updated shopping list.
    """

    return update_shopping_list(input.shopping_list, input.query)


if __name__ == "__main__":
    import time
    start_time = time.time()
    input = ShoppingListInput(shopping_list=["tomato", "Gajar", "garlic"], query="add ingredients for gajar ka halwa for 4 people")
    print(update_shopping_list(input.shopping_list, input.query))
    end_time = time.time()
    print(f"Time taken: {end_time - start_time} seconds")