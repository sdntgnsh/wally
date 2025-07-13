from fastapi import FastAPI
from api.routes.chat import router as chat_router
from api.routes.health import router as health_router
from api.routes.tools import router as tools_router

app = FastAPI()

# Register all routes
app.include_router(chat_router, prefix="/chat")
app.include_router(health_router, prefix="/health")
app.include_router(tools_router, prefix="/tools")
