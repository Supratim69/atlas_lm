import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from tools_grabfood import (
    get_merchant_status_tool,
    notify_customer_tool,
    re_route_driver_tool,
    get_nearby_merchants_tool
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
    get_merchant_status_tool,
    notify_customer_tool,
    re_route_driver_tool,
    get_nearby_merchants_tool
]

# Create LangGraph ReAct agent
agent = create_react_agent(llm, tools)

# Scenario
scenario = """
An order (Order_ID: GF_123) is placed at Merchant_ID: MFOOD_789.
The get_merchant_status tool detects a 40-minute kitchen prep time.
The agent should:
1. Notify the customer about the delay and offer a voucher for the inconvenience.
2. Re-route the driver (Driver_ID: DFOOD_456) to a short nearby delivery while waiting.
3. Suggest alternative merchants near the customer's location with shorter wait times.
"""

# Run agent
print("\n=== Running LangGraph Agent (GrabFood) ===\n")
state = agent.invoke({"messages": [("user", scenario)]})

# Extract all messages
messages = state["messages"]

# Final Output
final_ai_message = None
for msg in reversed(messages):
    if msg.type == "ai" and msg.content.strip():
        final_ai_message = msg.content
        break

print("\n=== Final Output ===")
print(final_ai_message if final_ai_message else "No final message found.")

# Reasoning Summary
print("\n=== Reasoning Summary ===")
for msg in messages:
    if msg.type == "tool":
        print(f"{msg.name} → Output: {msg.content}")