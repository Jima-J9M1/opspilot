from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


Priority = Literal["low", "medium", "high", "emergency"]
Status = Literal["new", "triaged", "scheduled", "overdue", "completed"]


class TriageRequest(BaseModel):
    request_text: str = Field(min_length=5)
    customer_name: str = "Sample Tenant"
    property_address: str = "Unit 4B, Sample Apartment"
    preferred_time: str = ""


class TriageResult(BaseModel):
    category: str
    required_skill: str
    priority: Priority
    safety_risk: str
    summary: str
    estimated_duration_minutes: int
    missing_information: list[str]
    recommended_action: str
    reasoning: str


class WorkOrderCreate(BaseModel):
    request_text: str
    customer_name: str = "Sample Tenant"
    property_address: str = "Unit 4B, Sample Apartment"
    preferred_time: str = ""
    triage: TriageResult


class WorkOrderUpdate(BaseModel):
    status: Status | None = None
    assigned_technician_id: str | None = None
    scheduled_start: datetime | None = None
    calendar_event_id: str | None = None


class WorkOrder(BaseModel):
    id: str
    request_text: str
    summary: str
    category: str
    required_skill: str
    priority: Priority
    status: Status
    customer_name: str
    property_address: str
    preferred_time: str
    assigned_technician_id: str | None
    scheduled_start: datetime | None
    estimated_duration_minutes: int
    calendar_event_id: str | None
    ai_reasoning: str
    missing_information: list[str]
    recommended_action: str
    created_at: datetime
    updated_at: datetime


class Technician(BaseModel):
    id: str
    name: str
    skills: list[str]
    service_area: str
    availability: list[dict[str, str]]
    active_job_count: int


class TechnicianRecommendation(BaseModel):
    technician: Technician
    scheduled_start: datetime
    scheduled_end: datetime
    reason: str


class ScheduleRequest(BaseModel):
    technician_id: str
    scheduled_start: datetime


class ScheduleResponse(BaseModel):
    work_order: WorkOrder
    calendar_event_id: str
    calendar_url: str


class Notification(BaseModel):
    id: str
    work_order_id: str
    recipient_type: Literal["customer", "technician"]
    channel: Literal["email"]
    subject: str
    body: str
    status: Literal["drafted", "sent", "mocked"]
    created_at: datetime


class NotificationResponse(BaseModel):
    notifications: list[Notification]

