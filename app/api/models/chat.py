from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str  # the input message sent by the client

class ChatResponse(BaseModel):
    response: str  