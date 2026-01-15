import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

# ---------------- TOOLS ----------------

search_tool = DuckDuckGoSearchRun()

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers together. Use this for math questions."""
    return a * b

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    return f"The weather in {city} is sunny and 25°C."

tools = [search_tool, multiply, get_weather]

# ---------------- LLM ----------------

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# ---------------- AGENT ----------------

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=(
        "You are a tool-calling assistant.\n"
        "Rules:\n"
        "- Use tools only when necessary\n"
        "- Do not guess\n"
        "- If a tool gives the answer, use it\n"
    )
)

# ---------------- CHAT LOOP ----------------

messages = [
    SystemMessage(content="You are a tool-calling assistant.")
]

print("--- AI Agent Started (type 'quit' to exit) ---")
print("Tools available: Search | Multiply | Weather")

while True:
    user_input = input("\nUser: ")
    if user_input.lower() in {"quit", "exit"}:
        break

    messages.append(HumanMessage(content=user_input))

    result = agent.invoke({"messages": messages})

    final_answer = result["messages"][-1].content
    print(f"\nFinal Answer: {final_answer}")

    messages.append(AIMessage(content=final_answer))
