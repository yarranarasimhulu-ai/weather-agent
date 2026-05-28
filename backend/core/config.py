import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

# Get the absolute path to the backend directory
BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_FILE = os.path.join(BACKEND_DIR, ".env")

class Settings(BaseSettings):
    # API Keys
    OPENAI_API_KEY: str
    OPENROUTER_API_KEY: str
    WEATHER_API_KEY: str
    
    # Database
    DATABASE_URL: str
    
    # Model
    MODEL_NAME: str = "openai/gpt-oss-120b:free"
    OPENAI_API_BASE: str = "https://openrouter.ai/api/v1"
    
    # App Settings
    PROJECT_NAME: str = "AI Weather Agent"
    VERSION: str = "1.0.0"
    
    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")

settings = Settings()
