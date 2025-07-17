from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from app.models import ChatRequest, ChatResponse, ErrorResponse, Message, RecommendationResponse, ShoppingListInput, TTSRequest
from typing import List
import aiofiles
import uuid
import openai
import os
from dotenv import load_dotenv
import glob
import requests

from app.tools.recommend_product_tool.tool import run_recommendation_pipeline
from app.systum_prompt import system_prompt

load_dotenv()  # Loads from .env into environment

# Set OpenAI API key for SDK
openai.api_key = os.getenv("OPENAI_API_KEY")
# Import your existing OpenAI functions
from app.chat_service import run_openai_chat, simple_chat

app = FastAPI(title="Chat API Backend", version="1.0.0")

# CORS middleware for frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Only allow specific domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
def ensure_system_prompt(messages: List[dict]) -> List[dict]:
    if messages and messages[0].get("role") == "system":
        return messages
    else:
        return [{"role": "system", "content": system_prompt}] + messages

def convert_message_content(content):
    """Convert Message content to OpenAI API format"""
    if isinstance(content, str):
        return content
    elif isinstance(content, list):
        # Convert multimodal content to OpenAI format
        openai_content = []
        for item in content:
            if hasattr(item, 'type'):
                if item.type == "text":
                    openai_content.append({"type": "text", "text": item.text})
                elif item.type == "image_url":
                    image_data = {"type": "image_url", "image_url": {"url": item.image_url.url}}
                    if item.image_url.detail:
                        image_data["image_url"]["detail"] = item.image_url.detail
                    openai_content.append(image_data)
            else:
                # Handle dict format directly
                openai_content.append(item)
        return openai_content
    return content

def process_messages_with_tools(messages: List[Message]) -> List[Message]:
    try:
        print("processing ")
        print(messages)
        message_history = [
            {
                "role": msg.role, 
                "content": convert_message_content(msg.content), 
                **({"id": msg.id} if msg.id else {})
            }
            for msg in messages
        ]
        message_history = ensure_system_prompt(message_history)
        result = run_openai_chat(message_history)

        if "error" in result:
            raise HTTPException(status_code=500, detail=result["error"])

        conversation = result.get("conversation", [])

        full_conversation = conversation

        return full_conversation

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OpenAI error: {str(e)}")
    
@app.get("/")
async def root():
    return {"message": "Chat API Backend", "status": "running"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        # This returns a list of messages (conversation)
        conversation = process_messages_with_tools(request.messages)

        # Ensure all are Message models
        message_objs = [
            msg if isinstance(msg, Message) else Message(**msg)
            for msg in conversation
        ]

        return ChatResponse(response=message_objs)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat: {str(e)}"
        )


    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat: {str(e)}"
        )


TEMP_DIR = "app/temp"
MAX_FILES = 50

@app.post("/tts", response_class=FileResponse)
async def tts(req: TTSRequest):
    try:
        # List of API keys to try in sequence
        api_keys = [
            os.getenv("PAPLA_API_KEY"),
            os.getenv("PAPLA_API_KEY_2"), 
            os.getenv("PAPLA_API_KEY_3")
        ]
        
        # Filter out None values
        api_keys = [key for key in api_keys if key is not None]
        
        if not api_keys:
            raise HTTPException(status_code=500, detail="No Papla API keys found in environment")
        
        url = "https://api.papla.media/v1/text-to-speech/6ce54263-cff6-457d-a72d-1387d0f28f6c"
        payload = {
            "text": req.text,
            "model_id": "papla_p1"
        }
        
        last_error = None
        
        # Try each API key in sequence
        for i, api_key in enumerate(api_keys):
            try:
                headers = {
                    "papla-api-key": api_key
                }
                
                response = requests.post(url, json=payload, headers=headers)
                
                if response.status_code == 200:
                    # Success! Break out of retry loop
                    break
                else:
                    last_error = f"API key {i+1} failed with status {response.status_code}"
                    continue
                    
            except Exception as e:
                last_error = f"API key {i+1} failed with error: {str(e)}"
                continue
        else:
            # All API keys failed
            raise HTTPException(status_code=500, detail=f"All Papla API keys failed. Last error: {last_error}")

        # Create the temp directory if it doesn't exist
        os.makedirs(TEMP_DIR, exist_ok=True)

        # Clean up if more than MAX_FILES exist
        files = sorted(
            glob.glob(f"{TEMP_DIR}/*.mp3"),
            key=os.path.getctime  # sort by creation time
        )
        if len(files) >= MAX_FILES:
            for file_path in files[:len(files) - MAX_FILES + 1]:
                os.remove(file_path)

        # Generate and save new TTS file
        filename = f"speech_{uuid.uuid4().hex}.mp3"
        filepath = os.path.join(TEMP_DIR, filename)

        async with aiofiles.open(filepath, "wb") as f:
            await f.write(response.content)  # content is bytes

        return FileResponse(
            path=filepath,
            media_type="audio/mpeg",
            filename="output.mp3"
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"TTS generation failed: {str(e)}")
    

@app.post("/recommendation", response_model=RecommendationResponse)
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


@app.post("/test-multimodal", response_model=ChatResponse)
async def test_multimodal(request: ChatRequest):
    """Test endpoint to verify multimodal message handling"""
    try:
        print("Testing multimodal message handling...")
        print(f"Received {len(request.messages)} messages")
        
        for i, msg in enumerate(request.messages):
            print(f"Message {i}: role={msg.role}, content_type={type(msg.content)}")
            if isinstance(msg.content, list):
                print(f"  Multimodal content with {len(msg.content)} items")
                for j, item in enumerate(msg.content):
                    print(f"    Item {j}: type={getattr(item, 'type', 'unknown')}")
            else:
                print(f"  String content: {msg.content[:50]}...")
        
        # Process messages normally
        conversation = process_messages_with_tools(request.messages)
        
        # Ensure all are Message models
        message_objs = [
            msg if isinstance(msg, Message) else Message(**msg)
            for msg in conversation
        ]
        
        return ChatResponse(response=message_objs)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error in multimodal test: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)