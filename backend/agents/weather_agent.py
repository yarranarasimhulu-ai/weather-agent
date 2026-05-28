
from typing import List, Dict, Any, Union
from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage, BaseMessage
from backend.core.config import settings
from backend.tools.weather_tools import (
    get_current_weather,
    get_forecast,
    get_clothing_recommendation,
    get_travel_advice,
    get_current_time
)
import json

class SimpleWeatherAgent:
    def __init__(self):
        # Initialize LLM via OpenRouter
        self.llm = ChatOpenAI(
            model=settings.MODEL_NAME,
            openai_api_key=settings.OPENROUTER_API_KEY,
            openai_api_base=settings.OPENAI_API_BASE,
            temperature=0.7,
            streaming=True,
            default_headers={
                "HTTP-Referer": "https://github.com/gemini-cli/weather-agent", # Required for OpenRouter
                "X-Title": "AI Weather Agent" # Required for OpenRouter
            }
        )
        
        # Define Tools
        self.tools = {
            "get_current_weather": get_current_weather,
            "get_forecast": get_forecast,
            "get_current_time": get_current_time,
            "get_clothing_recommendation": get_clothing_recommendation,
            "get_travel_advice": get_travel_advice
        }
        
        # Tool schemas for bind_tools
        self.tool_schemas = [
            {
                "name": "get_current_weather",
                "description": "Get live weather data for a city",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "city": {"type": "string"},
                        "units": {"type": "string", "enum": ["metric", "imperial"], "default": "metric"}
                    },
                    "required": ["city"]
                }
            },
            {
                "name": "get_forecast",
                "description": "Get 5-day weather forecast for a city",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "city": {"type": "string"},
                        "units": {"type": "string", "enum": ["metric", "imperial"], "default": "metric"}
                    },
                    "required": ["city"]
                }
            },
            {
                "name": "get_current_time",
                "description": "Get current date and time",
                "parameters": {"type": "object", "properties": {}}
            },
            {
                "name": "get_clothing_recommendation",
                "description": "Suggest clothes based on temp and description",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "temp": {"type": "number"},
                        "description": {"type": "string"},
                        "unit": {"type": "string", "default": "°C"}
                    },
                    "required": ["temp", "description"]
                }
            },
            {
                "name": "get_travel_advice",
                "description": "Get travel safety advice based on weather",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "temp": {"type": "number"},
                        "description": {"type": "string"}
                    },
                    "required": ["temp", "description"]
                }
            }
        ]
        
        self.llm_with_tools = self.llm.bind_tools(self.tool_schemas)

    async def ainvoke(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        user_input = input_data["input"]
        chat_history = input_data.get("chat_history", [])
        
        messages = [
            ("system", "You are a helpful and futuristic AI Weather Agent. "
                       "Use the provided tools to get weather information when asked. "
                       "Provide friendly and detailed responses."),
            *chat_history,
            HumanMessage(content=user_input)
        ]
        
        # Simple loop for tool calling (max 5 iterations to prevent loops)
        for _ in range(5):
            response = await self.llm_with_tools.ainvoke(messages)
            messages.append(response)
            
            if not response.tool_calls:
                break
                
            for tool_call in response.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                
                if tool_name in self.tools:
                    tool_func = self.tools[tool_name]
                    # Check if tool is async
                    import inspect
                    if inspect.iscoroutinefunction(tool_func):
                        result = await tool_func(**tool_args)
                    else:
                        result = tool_func(**tool_args)
                        
                    messages.append(ToolMessage(
                        tool_call_id=tool_call["id"],
                        content=json.dumps(result)
                    ))
        
        return {"output": messages[-1].content}

    async def astream(self, input_data: Dict[str, Any]):
        user_input = input_data["input"]
        chat_history = input_data.get("chat_history", [])
        
        messages = [
            ("system", "You are a helpful and futuristic AI Weather Agent. "
                       "Use the provided tools to get weather information when asked. "
                       "Provide friendly and detailed responses."),
            *chat_history,
            HumanMessage(content=user_input)
        ]
        
        for _ in range(5):
            full_response = None
            async for chunk in self.llm_with_tools.astream(messages):
                if chunk.content:
                    yield {"type": "token", "content": chunk.content}
                
                if full_response is None:
                    full_response = chunk
                else:
                    full_response += chunk
            
            messages.append(full_response)
            
            if not full_response.tool_calls:
                break
                
            for tool_call in full_response.tool_calls:
                yield {"type": "status", "content": f"Using tool: {tool_call['name']}"}
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                
                if tool_name in self.tools:
                    tool_func = self.tools[tool_name]
                    import inspect
                    if inspect.iscoroutinefunction(tool_func):
                        result = await tool_func(**tool_args)
                    else:
                        result = tool_func(**tool_args)
                        
                    messages.append(ToolMessage(
                        tool_call_id=tool_call["id"],
                        content=json.dumps(result)
                    ))
        
        yield {"type": "final", "content": messages[-1].content}

# Singleton instance
agent_instance = SimpleWeatherAgent()

def get_weather_agent_executor():
    return agent_instance
