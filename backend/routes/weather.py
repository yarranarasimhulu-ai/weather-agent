from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database.session import get_db
from backend.tools.weather_tools import get_current_weather, get_forecast
from backend.models.models import WeatherHistory, Conversation
from sqlalchemy import select

router = APIRouter()

@router.post("/conversations")
async def create_conversation(db: AsyncSession = Depends(get_db)):
    new_conv = Conversation()
    db.add(new_conv)
    await db.commit()
    await db.refresh(new_conv)
    return new_conv

@router.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

@router.get("/weather/{city}")
async def weather(city: str, units: str = "metric"):
    data = await get_current_weather(city, units)
    if "error" in data:
        raise HTTPException(status_code=404, detail=data["error"])
    return data

@router.get("/forecast/{city}")
async def forecast(city: str, units: str = "metric"):
    data = await get_forecast(city, units)
    if "error" in data:
        raise HTTPException(status_code=404, detail=data["error"])
    return data

@router.get("/history")
async def history(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(WeatherHistory).order_by(WeatherHistory.timestamp.desc()).limit(10))
    return result.scalars().all()
