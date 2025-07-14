from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.models import ChatRequest, ChatResponse, ErrorResponse, Message, RecommendationResponse, ShoppingListInput, ProductResult
from typing import List

from app.tools.recommend_product_tool.tool import run_recommendation_pipeline

# Import your existing OpenAI functions
from app.chat_service import run_openai_chat, simple_chat
import os
app = FastAPI(title="Chat API Backend", version="1.0.0")

# CORS middleware for frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def process_messages_with_tools(messages: List[Message]) -> List[Message]:
    try:
        print("processng ")
        print(messages)
        with open(os.path.join(os.path.dirname(__file__), "system_prompt.md"), "r") as f:
            system_prompt = f.read()
        messages.append({"role": "system", "content": system_prompt})
        message_history = [
            {"role": msg.role, "content": msg.content, **({"id": msg.id} if msg.id else {})}
            for msg in messages
        ]

        result = run_openai_chat(message_history)

        if "error" in result:
            raise HTTPException(status_code=500, detail=result["error"])

        conversation = result.get("conversation", [])

        full_conversation = conversation[-1]

        return full_conversation

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OpenAI error: {str(e)}")
    
@app.get("/")
async def root():
    return {"message": "Chat API Backend", "status": "running"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        ai_response = process_messages_with_tools(request.messages)

        # Ensure the returned value is a single Message object
        if isinstance(ai_response, list):
            last_msg = ai_response[-1]  # or the relevant one
        else:
            last_msg = ai_response

        # Convert to `Message` Pydantic model
        if isinstance(last_msg, dict):
            last_msg = Message(**last_msg)
        elif not isinstance(last_msg, Message):
            last_msg = Message(
                role=last_msg.role,
                content=last_msg.content,
                id=getattr(last_msg, "id", None),
                tool_calls=getattr(last_msg, "tool_calls", None),
                tool_call_id=getattr(last_msg, "tool_call_id", None),
                name=getattr(last_msg, "name", None),
            )

        return ChatResponse(response=last_msg)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat: {str(e)}"
        )


@app.get("/recommendation", response_model=RecommendationResponse)
async def recommendation_endpoint(payload: ShoppingListInput):
    try:
        result = run_recommendation_pipeline(payload.items)
        return result  # result is already in the shape: {"products": [...]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation failed: {str(e)}")
    

@app.post("/simple-chat", response_model=ChatResponse)
async def simple_chat_endpoint(request: ChatRequest):
    """Simple chat endpoint using your simple_chat function"""
    try:
        # Get the last user message
        user_message = ""
        for msg in reversed(request.messages):
            if msg.role == "user":
                user_message = msg.content
                break
        
        if not user_message:
            raise HTTPException(status_code=400, detail="No user message found")
        
        # Use your simple_chat function
        ai_response = simple_chat(user_message)
        
        return ChatResponse(response=ai_response)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error in simple chat: {str(e)}"
        )




if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)