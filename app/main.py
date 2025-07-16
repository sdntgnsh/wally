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

from app.tools.recommend_product_tool.tool import run_recommendation_pipeline


load_dotenv()  # Loads from .env into environment

# Set OpenAI API key for SDK
openai.api_key = os.getenv("OPENAI_API_KEY")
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

def process_messages_with_tools(messages: List[Message]) -> List[Message]:
    try:
        print("processng ")
        print(messages)
        message_history = [
            {"role": msg.role, "content": msg.content, **({"id": msg.id} if msg.id else {})}
            for msg in messages
        ]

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
        # Generate TTS response
        response = openai.audio.speech.create(
            model="tts-1",  # or "tts-1-hd"
            voice="nova",
            input=req.text
        )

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




if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)