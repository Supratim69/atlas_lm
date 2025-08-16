from langchain.tools import StructuredTool
from pydantic import BaseModel

# -------------------------
# Tool: contact_recipient_via_chat
# -------------------------
class ContactRecipientInput(BaseModel):
    recipient_id: str

def contact_recipient_via_chat(recipient_id: str) -> str:
    return f"Recipient {recipient_id} contacted via chat."

contact_recipient_via_chat_tool = StructuredTool.from_function(
    func=contact_recipient_via_chat,
    name="contact_recipient_via_chat",
    description="Contact recipient for delivery instructions.",
    args_schema=ContactRecipientInput
)

# -------------------------
# Tool: suggest_safe_drop_off
# -------------------------
class SafeDropOffInput(BaseModel):
    location: str

def suggest_safe_drop_off(location: str) -> str:
    return "Suggested: Building concierge."

suggest_safe_drop_off_tool = StructuredTool.from_function(
    func=suggest_safe_drop_off,
    name="suggest_safe_drop_off",
    description="Suggest a safe drop-off location.",
    args_schema=SafeDropOffInput
)

# -------------------------
# Tool: find_nearby_locker
# -------------------------
class NearbyLockerInput(BaseModel):
    location: str

def find_nearby_locker(location: str) -> str:
    return "Locker found at Main Street Mall."

find_nearby_locker_tool = StructuredTool.from_function(
    func=find_nearby_locker,
    name="find_nearby_locker",
    description="Find a secure parcel locker nearby.",
    args_schema=NearbyLockerInput
)