import os
from agent_framework import Agent
from agent_framework.openai import OpenAIChatClient
from agent_framework.devui import serve
from dotenv import load_dotenv

load_dotenv()

def get_weather(location: str) -> str:
    """Get weather for a location."""
    return f"Weather in {location}: 72°F and sunny"


client = OpenAIChatClient(
        api_key=os.environ["GROQ_API_KEY"],
        base_url="https://api.groq.com/openai/v1",
        model_id="llama-3.3-70b-versatile",
    )
agent = client.as_agent(
    name="ConversationAgent",
    instructions="You are a friendly assistant. Keep your answers brief.",
    tools=[get_weather]
)

agentboss = client.as_agent(
    name="boss agent",
    instructions="You are a boss. Keep your answers brief.",
    tools=[get_weather]
)


serve(entities=[agent, agentboss], auto_open=True, port=8081)