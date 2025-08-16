from langchain.tools import StructuredTool
from pydantic import BaseModel

# -------------------------
# Tool: initiate_mediation_flow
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

# -------------------------
# Tool: collect_evidence
# -------------------------
class EvidenceInput(BaseModel):
    order_id: str

def collect_evidence(order_id: str) -> str:
    return "Evidence collected: sealed bag, intact seal."

collect_evidence_tool = StructuredTool.from_function(
    func=collect_evidence,
    name="collect_evidence",
    description="Prompt both parties to submit photos and answers.",
    args_schema=EvidenceInput
)

# -------------------------
# Tool: analyze_evidence
# -------------------------
class AnalyzeEvidenceInput(BaseModel):
    evidence: str

def analyze_evidence(evidence: str) -> str:
    return "Merchant at fault."

analyze_evidence_tool = StructuredTool.from_function(
    func=analyze_evidence,
    name="analyze_evidence",
    description="Analyze evidence to determine fault.",
    args_schema=AnalyzeEvidenceInput
)

# -------------------------
# Tool: issue_instant_refund
# -------------------------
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

# -------------------------
# Tool: exonerate_driver
# -------------------------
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

# -------------------------
# Tool: log_merchant_packaging_feedback
# -------------------------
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