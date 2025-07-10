import enum
import json
import os
from openai import OpenAI
from dotenv import load_dotenv
from google import genai
from google.genai import types


def get_openai_client():
    load_dotenv(override=True)
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    return client

def get_gemini_client():
    load_dotenv(override=True)
    client = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY")
        )
    return client

    
def get_product_category(product: any ,type:str):
    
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

    client = get_gemini_client()
   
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
    
    if type == "croma":   
        product["category"]["main"] = "Electronics"
        product["category"]["sub"] = response.text["category"]
        product["category"]["sub_sub"] = response.text["sub_category"]
        
    else:
        product["category"]["main"] = response.text["category"]
        product["category"]["sub"] = response.text["sub_category"]
        product["category"]["sub_sub"] = response.text["sub_sub_category"]
    
    
    return product



if __name__ == "__main__":
    with open(os.path.join("database","data","products","croma.json"), "r") as f:
        products = json.load(f)
    for product in products:
        category = get_product_category(product, "croma")
        print(category)
        break
        