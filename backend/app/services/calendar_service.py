from datetime import timedelta
from uuid import uuid4

from googleapiclient.discovery import build

from app.config import get_settings
from app.schemas import ScheduleRequest, WorkOrder
from app.services.google_auth import get_google_credentials


def create_calendar_event(work_order: WorkOrder, schedule: ScheduleRequest, technician_name: str) -> tuple[str, str]:
    settings = get_settings()
    event_id = f"mock_cal_{uuid4().hex[:10]}"
    if settings.mock_integrations:
        return event_id, f"https://calendar.google.com/calendar/u/0/r/eventedit/{event_id}"

    creds = get_google_credentials()
    service = build("calendar", "v3", credentials=creds)
    scheduled_end = schedule.scheduled_start + timedelta(minutes=work_order.estimated_duration_minutes)
    event = {
        "summary": f"{work_order.priority.upper()}: {work_order.summary}",
        "location": work_order.property_address,
        "description": (
            f"Customer: {work_order.customer_name}\n"
            f"Technician: {technician_name}\n"
            f"Category: {work_order.category}\n"
            f"Required skill: {work_order.required_skill}\n"
            f"AI reasoning: {work_order.ai_reasoning}\n"
            f"Original request: {work_order.request_text}"
        ),
        "start": {
            "dateTime": schedule.scheduled_start.isoformat(),
        },
        "end": {
            "dateTime": scheduled_end.isoformat(),
        },
    }
    created = service.events().insert(calendarId=settings.google_calendar_id, body=event).execute()
    return created["id"], created.get("htmlLink", f"https://calendar.google.com/calendar/u/0/r/eventedit/{created['id']}")
