import asyncio
from backend.database.session import engine, Base
from backend.models.models import User, Preference, Conversation, Message, WeatherHistory

async def init_models():
    async with engine.begin() as conn:
        # For development: drop all tables first
        # await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    print("Database initialized successfully.")

if __name__ == "__main__":
    asyncio.run(init_models())
