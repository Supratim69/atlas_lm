from langchain.tools import StructuredTool
from pydantic import BaseModel


# -------------------------
# GrabCar Tools
# -------------------------
class TrafficInput(BaseModel):
    route: str


def check_traffic(route: str) -> str:
    route = route.lower()
    if "main street" in route:
        return "Heavy traffic due to accident on Main Street."
    elif "airport" in route:
        return "Moderate traffic, expect 10 min delay."
    else:
        return "Traffic is clear."


check_traffic_tool = StructuredTool.from_function(
    func=check_traffic,
    name="check_traffic",
    description="Check traffic conditions for a given route.",
    args_schema=TrafficInput
)


class RouteInput(BaseModel):
    start: str
    end: str


def calculate_alternative_route(start: str, end: str) -> str:
    if "downtown" in start.lower() and "airport" in end.lower():
        return "Alternative route via River Road: ETA 25 min."
    return f"Alternative route from {start} to {end}: ETA 15 min."


calculate_alternative_route_tool = StructuredTool.from_function(
    func=calculate_alternative_route,
    name="calculate_alternative_route",
    description="Find the fastest alternative route between two points.",
    args_schema=RouteInput
)


class NotifyInput(BaseModel):
    message: str


def notify_passenger_and_driver(message: str) -> str:
    return f"Passenger & driver notified: {message}"


notify_passenger_and_driver_tool = StructuredTool.from_function(
    func=notify_passenger_and_driver,
    name="notify_passenger_and_driver",
    description="Notify both passenger and driver with a message.",
    args_schema=NotifyInput
)


class FlightInput(BaseModel):
    flight_number: str


def check_flight_status(flight_number: str) -> str:
    if flight_number.endswith("9"):
        return f"Flight {flight_number} is delayed by 30 minutes."
    return f"Flight {flight_number} is on time."


check_flight_status_tool = StructuredTool.from_function(
    func=check_flight_status,
    name="check_flight_status",
    description="Check flight departure status.",
    args_schema=FlightInput
)


# -------------------------
# GrabFood Tools
# -------------------------
class MerchantStatusInput(BaseModel):
    merchant_id: str


def get_merchant_status(merchant_id: str) -> str:
    if merchant_id.endswith("9"):
        return "Merchant overloaded: 40 min prep time."
    return "Merchant available: 10 min prep time."


get_merchant_status_tool = StructuredTool.from_function(
    func=get_merchant_status,
    name="get_merchant_status",
    description="Get merchant's current order prep time and status.",
    args_schema=MerchantStatusInput
)


class NotifyCustomerInput(BaseModel):
    message: str


def notify_customer(message: str) -> str:
    return f"Customer notified: {message}"


notify_customer_tool = StructuredTool.from_function(
    func=notify_customer,
    name="notify_customer",
    description="Send a notification to the customer.",
    args_schema=NotifyCustomerInput
)


class ReRouteDriverInput(BaseModel):
    driver_id: str
    new_route: str


def re_route_driver(driver_id: str, new_route: str) -> str:
    return f"Driver {driver_id} rerouted via {new_route}"


re_route_driver_tool = StructuredTool.from_function(
    func=re_route_driver,
    name="re_route_driver",
    description="Reassign driver to a new route.",
    args_schema=ReRouteDriverInput
)


class NearbyMerchantsInput(BaseModel):
    location: str


def get_nearby_merchants(location: str) -> str:
    if "plaza" in location.lower():
        return "Nearby merchants: BurgerHub (15 min), PizzaTown (20 min)."
    return "Found 2 nearby merchants with <15 min prep time."


get_nearby_merchants_tool = StructuredTool.from_function(
    func=get_nearby_merchants,
    name="get_nearby_merchants",
    description="Find similar merchants nearby with shorter wait times.",
    args_schema=NearbyMerchantsInput
)


# -------------------------
# GrabMart Tools
# -------------------------
class MediationInput(BaseModel):
    order_id: str


def initiate_mediation_flow(order_id: str) -> str:
    return f"Mediation flow started for order {order_id}"


initiate_mediation_flow_tool = StructuredTool.from_function(
    func=initiate_mediation_flow,
    name="initiate_mediation_flow",
    description="Start real-time mediation between driver and customer.",
    args_schema=MediationInput
)


class EvidenceInput(BaseModel):
    evidence: str


def collect_evidence(evidence: str) -> str:
    return f"Evidence collected: {evidence}"


collect_evidence_tool = StructuredTool.from_function(
    func=collect_evidence,
    name="collect_evidence",
    description="Collect evidence details from customer and driver.",
    args_schema=EvidenceInput
)


class AnalyzeEvidenceInput(BaseModel):
    evidence: str


def analyze_evidence(evidence: str) -> str:
    evidence = evidence.lower()
    if "customer said: yes" in evidence and "driver said: yes" in evidence:
        return "Driver at fault (merchant packaging intact, seal intact)."
    elif "customer said: no" in evidence and "driver said: yes" in evidence:
        return "Merchant at fault (seal broken before handover)."
    elif "customer said: yes" in evidence and "driver said: no" in evidence:
        return "Merchant at fault (bag not sealed by merchant)."
    else:
        return "Unclear fault — escalate to support."


analyze_evidence_tool = StructuredTool.from_function(
    func=analyze_evidence,
    name="analyze_evidence",
    description="Analyze evidence to determine fault.",
    args_schema=AnalyzeEvidenceInput
)


class RefundInput(BaseModel):
    order_id: str


def issue_instant_refund(order_id: str) -> str:
    return f"Refund issued for order {order_id}"


issue_instant_refund_tool = StructuredTool.from_function(
    func=issue_instant_refund,
    name="issue_instant_refund",
    description="Refund the customer instantly.",
    args_schema=RefundInput
)


class ExonerateDriverInput(BaseModel):
    driver_id: str


def exonerate_driver(driver_id: str) -> str:
    return f"Driver {driver_id} cleared of fault."


exonerate_driver_tool = StructuredTool.from_function(
    func=exonerate_driver,
    name="exonerate_driver",
    description="Clear driver of fault.",
    args_schema=ExonerateDriverInput
)


class PackagingFeedbackInput(BaseModel):
    merchant_id: str
    feedback: str


def log_merchant_packaging_feedback(merchant_id: str, feedback: str) -> str:
    return f"Feedback sent to merchant {merchant_id}: {feedback}"


log_merchant_packaging_feedback_tool = StructuredTool.from_function(
    func=log_merchant_packaging_feedback,
    name="log_merchant_packaging_feedback",
    description="Send packaging feedback to merchant.",
    args_schema=PackagingFeedbackInput
)


# -------------------------
# GrabExpress Tools
# -------------------------
class ContactRecipientInput(BaseModel):
    recipient_id: str


def contact_recipient_via_chat(recipient_id: str) -> str:
    if recipient_id.endswith("6"):
        return f"Recipient {recipient_id} responded: Please leave with concierge."
    return f"Recipient {recipient_id} did not respond."


contact_recipient_via_chat_tool = StructuredTool.from_function(
    func=contact_recipient_via_chat,
    name="contact_recipient_via_chat",
    description="Contact recipient for delivery instructions.",
    args_schema=ContactRecipientInput
)


class SafeDropOffInput(BaseModel):
    location: str


def suggest_safe_drop_off(location: str) -> str:
    if "orchard" in location.lower():
        return "Suggested: Building concierge at 45 Orchard Lane."
    return "Suggested: Neighbor or security desk."


suggest_safe_drop_off_tool = StructuredTool.from_function(
    func=suggest_safe_drop_off,
    name="suggest_safe_drop_off",
    description="Suggest a safe drop-off location.",
    args_schema=SafeDropOffInput
)


class NearbyLockerInput(BaseModel):
    location: str


def find_nearby_locker(location: str) -> str:
    if "mall" in location.lower():
        return "Locker found at Main Street Mall."
    return "Locker found at Central Station."


find_nearby_locker_tool = StructuredTool.from_function(
    func=find_nearby_locker,
    name="find_nearby_locker",
    description="Find a secure parcel locker nearby.",
    args_schema=NearbyLockerInput
)

# -------------------------
# Export all tools
# -------------------------
all_tools = [
    check_traffic_tool, calculate_alternative_route_tool, notify_passenger_and_driver_tool, check_flight_status_tool,
    get_merchant_status_tool, notify_customer_tool, re_route_driver_tool, get_nearby_merchants_tool,
    initiate_mediation_flow_tool, collect_evidence_tool, analyze_evidence_tool, issue_instant_refund_tool,
    exonerate_driver_tool, log_merchant_packaging_feedback_tool,
    contact_recipient_via_chat_tool, suggest_safe_drop_off_tool, find_nearby_locker_tool
]
