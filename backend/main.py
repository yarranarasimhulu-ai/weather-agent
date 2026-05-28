import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes import weather
from backend.websocket import chat
from backend.core.config import settings
from backend.database.session import engine, Base
# Import models to ensure they are registered with Base.metadata
from backend.models import models 

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Futuristic AI Weather Agent API"
)

@app.on_event("startup")
async def startup():
    # Create tables if they don't exist
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(weather.router, prefix="/api", tags=["Weather"])
app.include_router(chat.router, tags=["Chat"])

@app.get("/")
async def root():
    return {
        "message": "Welcome to the AI Weather Agent API",
        "docs": "/docs"
    }

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
