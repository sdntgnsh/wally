from fastapi import APIRouter
from api.models.chat import ChatRequest, ChatResponse

router = APIRouter()

def process_text(text: str) -> str: # placeholder 
    return f"Processed: {text.upper()}"

@router.post("/", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    result = process_text(request.message)
    return {"response": result}
