
import json
import os
from dotenv import load_dotenv
from cerebras.cloud.sdk import Cerebras
from .schema import get_context, Category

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


def search_location(query:str,category:Category) -> list[str]:
    """
    This function searches for a location based on the query and category.
    
    Args:
        query (str): The query to search for a location.
        category (Category): The category of the location to search for.
    
    Returns:
        list[str]: The location details.
    """
    schema, system_prompt = get_context(category)
    client = get_crebras_client()
    completion_create_response = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": f"<user_query>\n{query}\n</user_query>"
            }           
        ],
        model="qwen-3-235b-a22b",
        response_format={
        "type": "json_schema", 
        "json_schema": {
            "name": "schema",
            "strict": True,
            "schema": schema
        }
    },
        stream=False,
        max_completion_tokens=40000,
        temperature=1,
        top_p=1,
    )
    
    return {"type": "location", "data": completion_create_response.choices[0].message.content}

if __name__ == "__main__":
    print(search_location("kali dal", Category.GROCERY))
