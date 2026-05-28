import httpx
from datetime import datetime
from typing import Optional, Dict, Any
from backend.core.config import settings

BASE_URL = "https://api.openweathermap.org/data/2.5"

async def get_current_weather(city: str, units: str = "metric") -> Dict[str, Any]:
    """Get live weather data for a specific city."""
    async with httpx.AsyncClient() as client:
        params = {
            "q": city,
            "appid": settings.WEATHER_API_KEY,
            "units": units
        }
        try:
            response = await client.get(f"{BASE_URL}/weather", params=params)
            if response.status_code == 401:
                return {"error": "Invalid Weather API Key. Please check your .env file."}
            elif response.status_code != 200:
                return {"error": f"Could not find weather for {city}"}
            
            data = response.json()
            return {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "description": data["weather"][0]["description"],
                "wind_speed": data["wind"]["speed"],
                "unit": "°C" if units == "metric" else "°F"
            }
        except Exception as e:
            return {"error": f"Weather service error: {str(e)}"}

async def get_forecast(city: str, units: str = "metric") -> Dict[str, Any]:
    """Get 5-day weather forecast for a city."""
    async with httpx.AsyncClient() as client:
        params = {
            "q": city,
            "appid": settings.WEATHER_API_KEY,
            "units": units
        }
        try:
            response = await client.get(f"{BASE_URL}/forecast", params=params)
            if response.status_code == 401:
                return {"error": "Invalid Weather API Key. Please check your .env file."}
            elif response.status_code != 200:
                return {"error": f"Could not find forecast for {city}"}
            
            data = response.json()
            # Simplify the forecast for the LLM
            forecasts = []
            for item in data["list"][:8]: # Next 24 hours (3-hour intervals)
                forecasts.append({
                    "time": item["dt_txt"],
                    "temp": item["main"]["temp"],
                    "description": item["weather"][0]["description"]
                })
            
            return {
                "city": data["city"]["name"],
                "forecasts": forecasts
            }
        except Exception as e:
            return {"error": f"Forecast service error: {str(e)}"}

def get_clothing_recommendation(temp: float, description: str, unit: str = "°C") -> str:
    """Suggest clothes based on temperature and weather description."""
    # Normalize to Celsius for logic
    c_temp = temp if unit == "°C" else (temp - 32) * 5/9
    
    recommendation = ""
    if c_temp < 0:
        recommendation = "It's freezing! Wear a heavy winter coat, scarf, gloves, and a hat."
    elif c_temp < 10:
        recommendation = "It's cold. A warm coat or heavy sweater is recommended."
    elif c_temp < 20:
        recommendation = "Cool weather. A light jacket or hoodie should be enough."
    else:
        recommendation = "It's warm. T-shirt and shorts are perfectly fine."
        
    if "rain" in description.lower():
        recommendation += " Don't forget an umbrella or a raincoat!"
    
    return recommendation

def get_travel_advice(temp: float, description: str) -> str:
    """Provide travel advice based on weather conditions."""
    desc = description.lower()
    if "storm" in desc or "thunderstorm" in desc:
        return "Severe weather warning: It's not a good time for travel or outdoor activities."
    elif "rain" in desc or "snow" in desc:
        return "Travel with caution. Roads might be slippery."
    else:
        return "Weather looks great for traveling and outdoor adventures!"

def get_current_time() -> str:
    """Get the current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
