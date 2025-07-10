import os
from openai import OpenAI
from dotenv import load_dotenv

def get_openai_client():
    load_dotenv(override=True)
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    return client

def get_gemini_client():
    load_dotenv(override=True)
    client = OpenAI(
        api_key=os.getenv("GEMINI_API_KEY"), 
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
        )
    return client

    
