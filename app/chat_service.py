import json
from tools.registry import FUNCTION_DEFINITIONS
from openai import OpenAI 
from dotenv import load_dotenv
import os
from runner import call_function

def get_openai_client() -> OpenAI:
    load_dotenv()
    openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    return openai_client




def run_openai_chat(input_messages: list[dict]):
    client = get_openai_client()
    
    response = client.responses.create(
        model="gpt-4.1",
        input=input_messages,
        tools=FUNCTION_DEFINITIONS,
        tool_choice="auto",
    )
    for tool_call in response.output:
        if tool_call.type != "function_call":
            continue
    
    input_messages.append(response.output[0])
    name = tool_call.name
    args = json.loads(tool_call.arguments)

    result = call_function(name, args)
    input_messages.append({
        "type": "function_call_output",
        "call_id": tool_call.call_id,
        "output": str(result)
    })
    tool_call = response.output[0]
