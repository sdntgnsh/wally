from fastapi import APIRouter
from api.models.chat import ChatRequest, ChatResponse

router = APIRouter()

def process_text(text: str) -> str: # placeholder 
    tool_output = "tool results"
    return {
        "text": text.upper(),
        "tool": tool_output
    }

@router.post("/", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    result = process_text(request.message)
    return result
