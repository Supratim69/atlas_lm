from langchain.tools import tool


# -------------------------
# GrabCar / Traffic Tools
# -------------------------
@tool
def check_traffic(route: str) -> str:
    """Check traffic conditions for a given route."""
    if "airport" in route.lower():
        return "Heavy traffic due to accident near Terminal Road."
    return "Traffic is clear."


@tool
def calculate_alternative_route(route: str) -> str:
    """Find the fastest alternative route. Input format: 'start -> end'."""
    try:
        start, end = [x.strip() for x in route.split("->")]
    except ValueError:
        return "Invalid format. Please provide 'start -> end'."
    return f"Alternative route from {start} to {end} via River Road: ETA 25 min."


@tool
def notify_passenger_and_driver(message: str) -> str:
    """Notify both passenger and driver."""
    return f"Passenger & driver notified: {message}"


@tool
def check_flight_status(flight_number: str) -> str:
    """Check flight departure status."""
    return "Flight delayed by 30 minutes."


# -------------------------
# GrabFood / GrabMart Tools
# -------------------------
@tool
def get_merchant_status(merchant_id: str) -> str:
    """Get merchant's current order prep time and status."""
    return "Merchant overloaded: 40 min prep time."


@tool
def notify_customer(message: str) -> str:
    """Send a notification to the customer."""
    return f"Customer notified: {message}"


@tool
def re_route_driver(details: str) -> str:
    """Reassign driver to a new route. Input format: 'driver_id -> new_route'."""
    try:
        driver_id, new_route = [x.strip() for x in details.split("->")]
    except ValueError:
        return "Invalid format. Please provide 'driver_id -> new_route'."
    return f"Driver {driver_id} rerouted via {new_route}"


@tool
def get_nearby_merchants(location: str) -> str:
    """Find similar merchants nearby with shorter wait times."""
    return "Found 3 nearby merchants with <15 min prep time."


@tool
def initiate_mediation_flow(order_id: str) -> str:
    """Start real-time mediation between driver and customer."""
    return f"Mediation flow started for order {order_id}"


@tool
def collect_evidence(order_id: str) -> str:
    """Prompt both parties to submit photos and answers."""
    return "Evidence collected: sealed bag, intact seal."


@tool
def analyze_evidence(evidence: str) -> str:
    """Analyze evidence to determine fault."""
    return "Merchant at fault."


@tool
def issue_instant_refund(order_id: str) -> str:
    """Refund the customer instantly."""
    return f"Refund issued for order {order_id}"


@tool
def exonerate_driver(driver_id: str) -> str:
    """Clear driver of fault."""
    return f"Driver {driver_id} cleared of fault."


@tool
def log_merchant_packaging_feedback(details: str) -> str:
    """Send packaging feedback to merchant. Input format: 'merchant_id -> feedback'."""
    try:
        merchant_id, feedback = [x.strip() for x in details.split("->")]
    except ValueError:
        return "Invalid format. Please provide 'merchant_id -> feedback'."
    return f"Feedback sent to merchant {merchant_id}: {feedback}"


# -------------------------
# GrabExpress Tools
# -------------------------
@tool
def contact_recipient_via_chat(recipient_id: str) -> str:
    """Contact recipient for delivery instructions."""
    return f"Recipient {recipient_id} contacted via chat."


@tool
def suggest_safe_drop_off(location: str) -> str:
    """Suggest a safe drop-off location."""
    return "Suggested: Building concierge."


@tool
def find_nearby_locker(location: str) -> str:
    """Find a secure parcel locker nearby."""
    return "Locker found at Main Street Mall."
