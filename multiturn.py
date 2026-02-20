# multiturn.py

import asyncio
import os
from dotenv import load_dotenv

from agent_framework.openai import OpenAIChatClient

load_dotenv()


async def main() -> None:
    # Use OpenAI-compatible endpoint (Groq works with this)
    client = OpenAIChatClient(
        api_key=os.environ["GROQ_API_KEY"],
        base_url="https://api.groq.com/openai/v1",
        model_id="llama-3.3-70b-versatile",
    )

    agent = client.as_agent(
        name="ConversationAgent",
        instructions="You are a friendly assistant. Keep your answers brief.",
    )

    session = agent.create_session()

    print("Agent: Hello! I'm here to chat. (Type 'exit' to end)")
    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == 'exit':
            print("Exiting...")
            break
        
        result = await agent.run(
            user_input,
            session=session,
        )
        print(f"Agent: {result}\n")

if __name__ == "__main__":
    asyncio.run(main())