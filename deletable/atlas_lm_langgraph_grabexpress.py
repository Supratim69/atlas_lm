import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from tools_grabexpress import (
    contact_recipient_via_chat_tool,
    suggest_safe_drop_off_tool,
    find_nearby_locker_tool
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
    contact_recipient_via_chat_tool,
    suggest_safe_drop_off_tool,
    find_nearby_locker_tool
]

# Create LangGraph ReAct agent
agent = create_react_agent(llm, tools)

# Scenario
scenario = """
A delivery partner (Driver_ID: DEXP_001) arrives at the destination (Address: 45 Orchard Lane),
but the recipient (Recipient_ID: RCP_456) is not available to receive a valuable package.
The agent should:
1. Contact the recipient via chat using Recipient_ID: RCP_456.
2. If permission is given, suggest a safe drop-off location near 45 Orchard Lane.
3. If no safe drop-off is possible, find a nearby locker for secure storage.
"""

# Run agent
print("\n=== Running LangGraph Agent (GrabExpress) ===\n")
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