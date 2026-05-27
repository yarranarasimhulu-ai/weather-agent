from typing import List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.models.models import Message as DBMessage
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage

class DatabaseMemory:
    def __init__(self, session: AsyncSession, conversation_id: int):
        self.session = session
        self.conversation_id = conversation_id

    async def get_messages(self) -> List[BaseMessage]:
        query = select(DBMessage).where(
            DBMessage.conversation_id == self.conversation_id
        ).order_by(DBMessage.timestamp)
        
        result = await self.session.execute(query)
        db_messages = result.scalars().all()
        
        langchain_messages = []
        for msg in db_messages:
            if msg.role == "user":
                langchain_messages.append(HumanMessage(content=msg.content))
            else:
                langchain_messages.append(AIMessage(content=msg.content))
        return langchain_messages

    async def add_message(self, role: str, content: str):
        new_msg = DBMessage(
            conversation_id=self.conversation_id,
            role=role,
            content=content
        )
        self.session.add(new_msg)
        await self.session.commit()
