from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.models import ChatRequest, ChatResponse, ErrorResponse, Message
from typing import List

# Import your existing OpenAI functions
from app.chat_service import run_openai_chat, simple_chat

app = FastAPI(title="Chat API Backend", version="1.0.0")

# CORS middleware for frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def process_messages_with_tools(messages: List[Message]) -> str:
    """
    Process messages using your existing OpenAI + tool calling implementation
    """
    try:
        print("Processing messages with tools...")
        print("Messages:", messages)
        # Convert Message objects to dict format your code expects
        message_history = []
        for msg in messages:
            message_dict = {
                "role": msg.role,
                "content": msg.content
            }
            # Add id if present (for tool calls)
            if msg.id:
                message_dict["id"] = msg.id
            message_history.append(message_dict)
        
        # Call your existing OpenAI function
        result = run_openai_chat(message_history)
        
        # Handle the response from your function
        if "error" in result:
            return f"Error: {result['error']}"
        
        # Extract the final message from your response format
        final_message = result.get("final_message")
        if final_message:
            return final_message
        
        # Fallback: try to get response from the response object
        if "response" in result and result["response"]:
            response_obj = result["response"]
            if hasattr(response_obj, 'output_text'):
                return response_obj.output_text
            elif hasattr(response_obj, 'output'):
                # Extract message content from output
                for item in response_obj.output:
                    if item.type == "message":
                        return item.content
        
        return "No response received"
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error in OpenAI processing: {str(e)}")

@app.get("/")
async def root():
    return {"message": "Chat API Backend", "status": "running"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Chat endpoint that uses your existing OpenAI implementation"""
    try:
        # Process messages with your existing OpenAI + tools code
        ai_response = process_messages_with_tools(request.messages)
        
        return ChatResponse(response=ai_response)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat: {str(e)}"
        )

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