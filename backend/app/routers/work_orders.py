from fastapi import APIRouter, HTTPException

from app.database import (
    create_work_order,
    get_technician,
    get_work_order,
    list_notifications,
    list_work_orders,
    save_notifications,
    update_work_order,
)
from app.schemas import (
    NotificationResponse,
    ScheduleRequest,
    ScheduleResponse,
    TriageRequest,
    TriageResult,
    WorkOrder,
    WorkOrderCreate,
    WorkOrderUpdate,
)
from app.services.calendar_service import create_calendar_event
from app.services.gemini_service import triage_request
from app.services.gmail_service import create_notifications
from app.services.technician_matcher import recommend_technician

router = APIRouter(prefix="/api/work-orders", tags=["work orders"])


@router.post("/triage", response_model=TriageResult)
def triage(payload: TriageRequest) -> TriageResult:
    return triage_request(payload)


@router.post("", response_model=WorkOrder)
def create(payload: WorkOrderCreate) -> WorkOrder:
    return create_work_order(payload)


@router.get("", response_model=list[WorkOrder])
def list_all() -> list[WorkOrder]:
    return list_work_orders()


@router.get("/{work_order_id}", response_model=WorkOrder)
def get_one(work_order_id: str) -> WorkOrder:
    try:
        return get_work_order(work_order_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Work order not found") from None


@router.patch("/{work_order_id}", response_model=WorkOrder)
def update_one(work_order_id: str, payload: WorkOrderUpdate) -> WorkOrder:
    try:
        return update_work_order(work_order_id, payload)
    except KeyError:
        raise HTTPException(status_code=404, detail="Work order not found") from None


@router.post("/{work_order_id}/match-technician")
def match_technician(work_order_id: str):
    try:
        work_order = get_work_order(work_order_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Work order not found") from None
    return recommend_technician(work_order)


@router.post("/{work_order_id}/schedule", response_model=ScheduleResponse)
def schedule(work_order_id: str, payload: ScheduleRequest) -> ScheduleResponse:
    try:
        work_order = get_work_order(work_order_id)
        technician = get_technician(payload.technician_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Work order or technician not found") from None

    event_id, calendar_url = create_calendar_event(work_order, payload, technician.name)
    updated = update_work_order(
        work_order_id,
        WorkOrderUpdate(
            status="scheduled",
            assigned_technician_id=payload.technician_id,
            scheduled_start=payload.scheduled_start,
            calendar_event_id=event_id,
        ),
    )
    return ScheduleResponse(work_order=updated, calendar_event_id=event_id, calendar_url=calendar_url)


@router.post("/{work_order_id}/notifications", response_model=NotificationResponse)
def notifications(work_order_id: str) -> NotificationResponse:
    try:
        work_order = get_work_order(work_order_id)
        technician = get_technician(work_order.assigned_technician_id or "")
    except KeyError:
        raise HTTPException(status_code=404, detail="Work order or assigned technician not found") from None

    try:
        generated = create_notifications(work_order, technician.name)
    except RuntimeError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error
    return NotificationResponse(notifications=save_notifications(generated))


@router.get("/{work_order_id}/notifications", response_model=NotificationResponse)
def get_notifications(work_order_id: str) -> NotificationResponse:
    return NotificationResponse(notifications=list_notifications(work_order_id))
