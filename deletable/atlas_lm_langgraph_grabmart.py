import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from tools_grabmart import (
    initiate_mediation_flow_tool,
    collect_evidence_tool,
    analyze_evidence_tool,
    issue_instant_refund_tool,
    exonerate_driver_tool,
    log_merchant_packaging_feedback_tool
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
    initiate_mediation_flow_tool,
    collect_evidence_tool,
    analyze_evidence_tool,
    issue_instant_refund_tool,
    exonerate_driver_tool,
    log_merchant_packaging_feedback_tool
]

# Create LangGraph ReAct agent
agent = create_react_agent(llm, tools)

# Scenario
scenario = """
At the customer's doorstep, a spilled drink is discovered for Order_ID: GMART_321.
It is unclear if the cause is poor merchant packaging or driver mishandling.
The agent should:
1. Initiate mediation flow for Order_ID: GMART_321.
2. Collect evidence from both the driver (Driver_ID: DMART_654) and the customer.
3. Analyze the evidence to determine fault.
4. If the merchant (Merchant_ID: MMART_987) is at fault:
   - Issue an instant refund to the customer.
   - Exonerate the driver.
   - Log packaging feedback for Merchant_ID: MMART_987.
"""

# Run agent
print("\n=== Running LangGraph Agent (GrabMart) ===\n")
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