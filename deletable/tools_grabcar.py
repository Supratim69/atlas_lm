from langchain.tools import StructuredTool
from pydantic import BaseModel


# -------------------------
# Tool: check_traffic
# -------------------------
class TrafficInput(BaseModel):
    route: str


def check_traffic(route: str) -> str:
    if "airport" in route.lower():
        return "Heavy traffic due to accident near Terminal Road."
    return "Traffic is clear."


check_traffic_tool = StructuredTool.from_function(
    func=check_traffic,
    name="check_traffic",
    description="Check traffic conditions for a given route.",
    args_schema=TrafficInput
)


# -------------------------
# Tool: calculate_alternative_route
# -------------------------
class RouteInput(BaseModel):
    start: str
    end: str


def calculate_alternative_route(start: str, end: str) -> str:
    return f"Alternative route from {start} to {end} via River Road: ETA 25 min."


calculate_alternative_route_tool = StructuredTool.from_function(
    func=calculate_alternative_route,
    name="calculate_alternative_route",
    description="Find the fastest alternative route between two points.",
    args_schema=RouteInput
)


# -------------------------
# Tool: notify_passenger_and_driver
# -------------------------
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


# -------------------------
# Tool: check_flight_status
# -------------------------
class FlightInput(BaseModel):
    flight_number: str


def check_flight_status(flight_number: str) -> str:
    return "Flight delayed by 30 minutes."


check_flight_status_tool = StructuredTool.from_function(
    func=check_flight_status,
    name="check_flight_status",
    description="Check flight departure status.",
    args_schema=FlightInput
)
