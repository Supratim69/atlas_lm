import os
import io
import sys
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import initialize_agent, AgentType
from tools import (
    check_traffic, calculate_alternative_route, notify_passenger_and_driver,
    check_flight_status, get_merchant_status, notify_customer, re_route_driver,
    get_nearby_merchants, initiate_mediation_flow, collect_evidence,
    analyze_evidence, issue_instant_refund, exonerate_driver,
    log_merchant_packaging_feedback, contact_recipient_via_chat,
    suggest_safe_drop_off, find_nearby_locker
)

load_dotenv()
gemini_key = os.getenv("GEMINI_API_KEY")
if not gemini_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=gemini_key
)

tools = [
    check_traffic, calculate_alternative_route, notify_passenger_and_driver,
    check_flight_status, get_merchant_status, notify_customer, re_route_driver,
    get_nearby_merchants, initiate_mediation_flow, collect_evidence,
    analyze_evidence, issue_instant_refund, exonerate_driver,
    log_merchant_packaging_feedback, contact_recipient_via_chat,
    suggest_safe_drop_off, find_nearby_locker
]


# ---------------------------
# Helper: List scenarios
# ---------------------------
def list_scenarios():
    files = os.listdir("../scenarios")
    return [f for f in files if f.endswith(".txt")]


def load_scenario(filename):
    with open(os.path.join("../scenarios", filename), "r", encoding="utf-8") as f:
        return f.read()


def run_with_summary(agent, scenario_text):
    import re
    old_stdout = sys.stdout
    sys.stdout = buffer = io.StringIO()

    result = agent.invoke(scenario_text)

    sys.stdout = old_stdout
    output_text = buffer.getvalue()

    steps = []
    current_tool = None
    action_input = None

    for line in output_text.splitlines():
        line_stripped = line.strip()

        # Match tool name more flexibly
        if line_stripped.lower().startswith("action:"):
            current_tool = line_stripped.split("Action:")[-1].strip()

        elif line_stripped.lower().startswith("action input:"):
            action_input = line_stripped.split("Action Input:")[-1].strip()

        elif line_stripped.lower().startswith("observation:"):
            observation = line_stripped.split("Observation:")[-1].strip()
            steps.append(f"{current_tool} → Input: {action_input} → Output: {observation}")

    return result, steps


if __name__ == "__main__":
    scenarios = list_scenarios()
    print("\nAvailable Scenarios:")
    for i, s in enumerate(scenarios, start=1):
        print(f"{i}. {s.replace('_', ' ').replace('.txt', '')}")

    choice = input("\nSelect a scenario number: ")
    try:
        choice = int(choice) - 1
        scenario_file = scenarios[choice]
    except (ValueError, IndexError):
        print("Invalid choice.")
        exit()

    scenario_text = load_scenario(scenario_file)
    print(f"\nRunning scenario: {scenario_file}\n")

    # Recreate agent fresh for each run
    agent = initialize_agent(
        tools,
        llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )

    result, steps = run_with_summary(agent, scenario_text)

    print("\n=== Final Output ===")
    print(result)

    print("\n=== Reasoning Summary ===")
    if steps:
        print("\n".join(steps))
    else:
        print("No steps captured.")
