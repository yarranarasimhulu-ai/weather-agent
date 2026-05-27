import json
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database.session import SessionLocal
from backend.agents.weather_agent import get_weather_agent_executor
from backend.memory.db_memory import DatabaseMemory
from langchain_core.callbacks import BaseCallbackHandler

class StreamingWebsocketCallbackHandler(BaseCallbackHandler):
    def __init__(self, websocket: WebSocket):
        self.websocket = websocket

    async def on_llm_new_token(self, token: str, **kwargs) -> None:
        await self.websocket.send_text(json.dumps({"type": "token", "content": token}))

router = APIRouter()

@router.websocket("/ws/chat/{conversation_id}")
async def websocket_endpoint(websocket: WebSocket, conversation_id: int):
    await websocket.accept()
    
    async with SessionLocal() as db:
        # Ensure conversation exists to avoid FK error
        from backend.models.models import Conversation
        from sqlalchemy import select
        
        conv = await db.get(Conversation, conversation_id)
        if not conv:
            # Create a default conversation if not found
            new_conv = Conversation(id=conversation_id)
            db.add(new_conv)
            await db.commit()
            
        memory = DatabaseMemory(db, conversation_id)
        agent = get_weather_agent_executor()
        
        try:
            while True:
                data = await websocket.receive_text()
                message_data = json.loads(data)
                user_input = message_data.get("message")
                
                if not user_input:
                    continue
                
                # Save user message to DB
                await memory.add_message("user", user_input)
                
                # Get chat history
                history = await memory.get_messages()
                
                ai_full_content = ""
                async for chunk in agent.astream({
                    "input": user_input,
                    "chat_history": history
                }):
                    if chunk["type"] == "token":
                        ai_full_content += chunk["content"]
                        await websocket.send_text(json.dumps(chunk))
                    elif chunk["type"] == "status":
                        await websocket.send_text(json.dumps(chunk))
                    elif chunk["type"] == "final":
                        ai_full_content = chunk["content"]
                
                # Save AI message to DB
                await memory.add_message("assistant", ai_full_content)
                
                # Send a completion signal
                await websocket.send_text(json.dumps({
                    "type": "message",
                    "role": "assistant",
                    "content": ai_full_content
                }))
                
        except WebSocketDisconnect:
            print(f"Client disconnected from conversation {conversation_id}")
        except Exception as e:
            print(f"WebSocket error: {e}")
            await websocket.send_text(json.dumps({"type": "error", "content": str(e)}))
