from fastapi import APIRouter
from api.models.chat import ChatRequest, ChatResponse

router = APIRouter()



# input_messages.append({                               # append result message
#     "type": "function_call_output", # format from openai website
#     "call_id": tool_call.call_id,
#     "output": str(result)
# })

def process_text(text: str) -> str: # placeholder 
    
    tool_output = "tool results"
    return {
        "role": text.upper(),
        "id": "101010",
        "content": tool_output
    }

@router.post("/", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    result = process_text(request.message)
    return result
