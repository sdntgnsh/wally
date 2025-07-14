from pydantic import BaseModel
from typing import List, Optional

class Message(BaseModel):
    role: str
    content: str
    id: Optional[str] = None  # for tool calls

class ChatRequest(BaseModel):
    messages: List[Message]

class ChatResponse(BaseModel):
    response: str

class ErrorResponse(BaseModel):
    error: str
    message: str