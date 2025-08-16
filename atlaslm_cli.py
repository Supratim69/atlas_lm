import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from tools import all_tools

# -------------------------
# Load API key
# -------------------------
load_dotenv()
gemini_key = os.getenv("GEMINI_API_KEY")
if not gemini_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

# -------------------------
# LLM setup
# -------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=gemini_key
)

# -------------------------
# Create LangGraph agent
# -------------------------
agent = create_react_agent(llm, all_tools)

# -------------------------
# Scenario loader
# -------------------------
def list_scenarios():
    files = os.listdir("scenarios")
    return [f for f in files if f.endswith(".txt")]

def load_scenario(filename):
    with open(os.path.join("scenarios", filename), "r", encoding="utf-8") as f:
        return f.read()

# -------------------------
# Run agent with reasoning summary
# -------------------------
def run_with_summary(agent, scenario_text):
    state = agent.invoke({"messages": [("user", scenario_text)]})
    messages = state["messages"]

    # Final AI message
    final_ai_message = None
    for msg in reversed(messages):
        if msg.type == "ai" and msg.content.strip():
            final_ai_message = msg.content
            break

    # Build chain of thought (Thought/Action/Observation)
    thoughts = []
    steps = []
    for msg in messages:
        if msg.type == "ai" and "function_call" in msg.additional_kwargs:
            fn = msg.additional_kwargs["function_call"]["name"]
            args = msg.additional_kwargs["function_call"]["arguments"]
            thoughts.append(f"Thought: Decided to call {fn} with {args}")
        elif msg.type == "tool":
            steps.append(f"Observation: {msg.name} → {msg.content}")

    return final_ai_message, thoughts, steps

# -------------------------
# Main CLI
# -------------------------
if __name__ == "__main__":
    scenarios = list_scenarios()
    print("\nAvailable Scenarios:")
    for i, s in enumerate(scenarios, start=1):
        print(f"{i}. {s.replace('_', ' ').replace('.txt', '')}")
    print(f"{len(scenarios) + 1}. [Sandbox Mode] Enter your own scenario")

    choice = input("\nSelect a scenario number: ")

    try:
        choice = int(choice) - 1
    except ValueError:
        print("Invalid choice.")
        exit()

    if choice == len(scenarios):
        # Sandbox Mode
        scenario_text = input("\nType your custom scenario:\n")
    elif 0 <= choice < len(scenarios):
        scenario_file = scenarios[choice]
        scenario_text = load_scenario(scenario_file)
    else:
        print("Invalid choice.")
        exit()

    final_output, thoughts, steps = run_with_summary(agent, scenario_text)

    print("\n=== Final Output ===")
    print(final_output if final_output else "No final message found.")

    print("\n=== Chain of Thought ===")
    if thoughts:
        print("\n".join(thoughts))
    else:
        print("No reasoning captured.")

    print("\n=== Reasoning Summary ===")
    if steps:
        print("\n".join(steps))
    else:
        print("No steps captured.")