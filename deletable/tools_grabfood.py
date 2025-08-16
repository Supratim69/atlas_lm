from langchain.tools import StructuredTool
from pydantic import BaseModel

# -------------------------
# Tool: get_merchant_status
# -------------------------
class MerchantStatusInput(BaseModel):
    merchant_id: str

def get_merchant_status(merchant_id: str) -> str:
    return "Merchant overloaded: 40 min prep time."

get_merchant_status_tool = StructuredTool.from_function(
    func=get_merchant_status,
    name="get_merchant_status",
    description="Get merchant's current order prep time and status.",
    args_schema=MerchantStatusInput
)

# -------------------------
# Tool: notify_customer
# -------------------------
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

# -------------------------
# Tool: re_route_driver
# -------------------------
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

# -------------------------
# Tool: get_nearby_merchants
# -------------------------
class NearbyMerchantsInput(BaseModel):
    location: str

def get_nearby_merchants(location: str) -> str:
    return "Found 3 nearby merchants with <15 min prep time."

get_nearby_merchants_tool = StructuredTool.from_function(
    func=get_nearby_merchants,
    name="get_nearby_merchants",
    description="Find similar merchants nearby with shorter wait times.",
    args_schema=NearbyMerchantsInput
)