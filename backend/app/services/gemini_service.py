import json
import re

from app.config import get_settings
from app.schemas import TriageRequest, TriageResult, WorkOrder


def _mock_triage(payload: TriageRequest) -> TriageResult:
    text = payload.request_text.lower()
    if any(word in text for word in ["burning", "spark", "smoke", "shock", "outlet"]):
        return TriageResult(
            category="electrical",
            required_skill="electrical",
            priority="emergency",
            safety_risk="possible electrical fire or shock hazard",
            summary="Possible electrical hazard reported",
            estimated_duration_minutes=120,
            missing_information=[],
            recommended_action="Escalate immediately and schedule an emergency electrical technician",
            reasoning="Burning smells, sparks, smoke, or shock reports can indicate fire risk and should be handled urgently.",
        )
    if any(word in text for word in ["ac", "air conditioning", "cooling", "hot", "hvac"]):
        return TriageResult(
            category="hvac",
            required_skill="hvac",
            priority="high" if "very hot" in text else "medium",
            safety_risk="heat discomfort or habitability issue",
            summary="Air conditioning is not working",
            estimated_duration_minutes=90,
            missing_information=[],
            recommended_action="Schedule HVAC technician visit",
            reasoning="Loss of cooling can affect tenant comfort and may become urgent in hot conditions.",
        )
    if any(word in text for word in ["leak", "water", "sink", "toilet", "pipe"]):
        return TriageResult(
            category="plumbing",
            required_skill="plumbing",
            priority="high",
            safety_risk="possible water damage",
            summary="Plumbing leak or water issue reported",
            estimated_duration_minutes=90,
            missing_information=[],
            recommended_action="Schedule urgent plumbing visit",
            reasoning="Active water issues can damage flooring, cabinetry, and nearby units if delayed.",
        )
    return TriageResult(
        category="general maintenance",
        required_skill="general maintenance",
        priority="medium",
        safety_risk="none identified",
        summary="General maintenance request",
        estimated_duration_minutes=60,
        missing_information=["Confirm the affected room or unit area"],
        recommended_action="Collect missing details and schedule a general maintenance visit",
        reasoning="The request needs more detail before a specialized technician can be assigned.",
    )


def _extract_json(text: str) -> dict:
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("Gemini response did not contain JSON")
    return json.loads(match.group(0))


def triage_request(payload: TriageRequest) -> TriageResult:
    settings = get_settings()
    if not settings.gemini_api_key:
        return _mock_triage(payload)

    try:
        from google import genai

        client = genai.Client(api_key=settings.gemini_api_key)
        prompt = f"""
You are OpsPilot, an AI dispatcher for property maintenance teams.
Convert the maintenance request into strict JSON only.

Request: {payload.request_text}
Customer: {payload.customer_name}
Property: {payload.property_address}
Preferred time: {payload.preferred_time or "not provided"}

Return this exact JSON shape:
{{
  "category": "plumbing | electrical | hvac | appliance | general maintenance",
  "required_skill": "plumbing | electrical | hvac | appliance | general maintenance | emergency",
  "priority": "low | medium | high | emergency",
  "safety_risk": "short safety risk summary",
  "summary": "short work order summary",
  "estimated_duration_minutes": 60,
  "missing_information": ["question or missing field"],
  "recommended_action": "specific next action",
  "reasoning": "brief operational reasoning"
}}

Escalate fire, gas smell, electrical burning smell, flooding, or shock risk as emergency.
Do not include markdown.
"""
        response = client.models.generate_content(model=settings.gemini_model, contents=prompt)
        data = _extract_json(response.text or "")
        return TriageResult(**data)
    except Exception:
        return _mock_triage(payload)


def generate_notifications(work_order: WorkOrder, technician_name: str) -> tuple[str, str]:
    customer = (
        f"Your maintenance request for {work_order.summary.lower()} has been scheduled. "
        f"{technician_name} will handle the visit. Priority: {work_order.priority}. "
        "If the situation becomes unsafe, please contact emergency services or building management immediately."
    )
    technician = (
        f"New {work_order.priority}-priority job: {work_order.summary}. "
        f"Category: {work_order.category}. Location: {work_order.property_address}. "
        f"Estimated duration: {work_order.estimated_duration_minutes} minutes. "
        f"Dispatcher note: {work_order.ai_reasoning}"
    )
    return customer, technician

