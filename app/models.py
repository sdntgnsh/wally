from pydantic import BaseModel, HttpUrl
from typing import Optional, List, Literal, Dict, Any, Union

class ToolCallFunction(BaseModel):
    name: str
    arguments: str  # OpenAI returns this as a raw JSON string

class ToolCall(BaseModel):
    id: str
    function: ToolCallFunction


class TTSRequest(BaseModel):
    text: str

# New types for multimodal content
class TextContent(BaseModel):
    type: Literal["text"]
    text: str

class ImageUrl(BaseModel):
    url: str
    detail: Optional[Literal["low", "high", "auto"]] = None

class ImageContent(BaseModel):
    type: Literal["image_url"]
    image_url: ImageUrl

# Union type for content items
ContentItem = Union[TextContent, ImageContent]

class Message(BaseModel):
    role: Literal["user", "assistant", "system", "tool"]
    content: Optional[Union[str, List[ContentItem]]] = None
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