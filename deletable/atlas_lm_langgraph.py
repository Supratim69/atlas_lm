import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from tools_grabcar import (
    check_traffic_tool,
    calculate_alternative_route_tool,
    notify_passenger_and_driver_tool,
    check_flight_status_tool
)

# Load API key
load_dotenv()
gemini_key = os.getenv("GEMINI_API_KEY")
if not gemini_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

# LLM setup
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=gemini_key
)

# Tool list
tools = [
    check_traffic_tool,
    calculate_alternative_route_tool,
    notify_passenger_and_driver_tool,
    check_flight_status_tool
]

# Create LangGraph ReAct agent
agent = create_react_agent(llm, tools)

# Scenario
scenario = """
A passenger is on an urgent trip from Downtown Plaza to the airport.
The check_traffic tool detects a major accident on Main Street.
The agent should:
1. Calculate an alternative route from Downtown Plaza to the airport.
2. Notify passenger and driver of the new route and ETA.
3. Check the status of flight FLT_789 to reduce passenger anxiety.
"""

# Run agent
print("\n=== Running LangGraph Agent ===\n")
state = agent.invoke({"messages": [("user", scenario)]})

# Extract all messages
messages = state["messages"]

# -------------------------
# Extract Final AI Message
# -------------------------
final_ai_message = None
for msg in reversed(messages):
    if msg.type == "ai" and msg.content.strip():
        final_ai_message = msg.content
        break

print("\n=== Final Output ===")
print(final_ai_message if final_ai_message else "No final message found.")

# -------------------------
# Reasoning Summary
# -------------------------
print("\n=== Reasoning Summary ===")
for msg in messages:
    if msg.type == "tool":
        print(f"{msg.name} → Output: {msg.content}")