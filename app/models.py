from pydantic import BaseModel, HttpUrl
from typing import Optional, List, Literal, Dict, Any

class ToolCallFunction(BaseModel):
    name: str
    arguments: str  # OpenAI returns this as a raw JSON string

class ToolCall(BaseModel):
    id: str
    function: ToolCallFunction


class TTSRequest(BaseModel):
    text: str

class Message(BaseModel):
    role: Literal["user", "assistant", "system", "tool"]
    content: Optional[str] = None
    id: Optional[str] = None  # For matching tool calls
    tool_calls: Optional[List[ToolCall]] = None  # For assistant tool call messages
    tool_call_id: Optional[str] = None  # For tool response messages
    name: Optional[str] = None  # Tool name (for role='tool')

class ChatRequest(BaseModel):
    messages: List[Message]

class ChatResponse(BaseModel):
    response: List[Message]

class ErrorResponse(BaseModel):
    error: str
    message: str

class ShoppingListInput(BaseModel):
    items: List[str]


class ProductResult(BaseModel):
    category: str
    product: Dict[str, Any]


class RecommendationResponse(BaseModel):
    type: str
    data: List[Any]  