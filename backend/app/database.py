import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from app.config import get_settings
from app.schemas import Notification, Technician, WorkOrder, WorkOrderCreate, WorkOrderUpdate


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def connect() -> sqlite3.Connection:
    settings = get_settings()
    Path(settings.database_path).parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(settings.database_path)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    with connect() as db:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS work_orders (
                id TEXT PRIMARY KEY,
                request_text TEXT NOT NULL,
                summary TEXT NOT NULL,
                category TEXT NOT NULL,
                required_skill TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL,
                customer_name TEXT NOT NULL,
                property_address TEXT NOT NULL,
                preferred_time TEXT NOT NULL,
                assigned_technician_id TEXT,
                scheduled_start TEXT,
                estimated_duration_minutes INTEGER NOT NULL,
                calendar_event_id TEXT,
                ai_reasoning TEXT NOT NULL,
                missing_information TEXT NOT NULL,
                recommended_action TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS notifications (
                id TEXT PRIMARY KEY,
                work_order_id TEXT NOT NULL,
                recipient_type TEXT NOT NULL,
                channel TEXT NOT NULL,
                subject TEXT NOT NULL,
                body TEXT NOT NULL,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        db.commit()


TECHNICIANS: list[Technician] = [
    Technician(
        id="tech_001",
        name="Dawit Alemu",
        skills=["plumbing", "general maintenance"],
        service_area="Addis Ababa",
        availability=[{"start": "2026-04-27T09:00:00+03:00", "end": "2026-04-27T13:00:00+03:00"}],
        active_job_count=2,
    ),
    Technician(
        id="tech_002",
        name="Mekdes Tadesse",
        skills=["electrical", "appliance"],
        service_area="Addis Ababa",
        availability=[{"start": "2026-04-27T08:00:00+03:00", "end": "2026-04-27T12:00:00+03:00"}],
        active_job_count=1,
    ),
    Technician(
        id="tech_003",
        name="Samuel Bekele",
        skills=["hvac", "general maintenance"],
        service_area="Addis Ababa",
        availability=[{"start": "2026-04-27T10:00:00+03:00", "end": "2026-04-27T16:00:00+03:00"}],
        active_job_count=0,
    ),
    Technician(
        id="tech_004",
        name="Hana Tesfaye",
        skills=["plumbing", "electrical", "emergency"],
        service_area="Addis Ababa",
        availability=[{"start": "2026-04-27T07:00:00+03:00", "end": "2026-04-27T18:00:00+03:00"}],
        active_job_count=3,
    ),
]


def row_to_work_order(row: sqlite3.Row) -> WorkOrder:
    return WorkOrder(
        id=row["id"],
        request_text=row["request_text"],
        summary=row["summary"],
        category=row["category"],
        required_skill=row["required_skill"],
        priority=row["priority"],
        status=row["status"],
        customer_name=row["customer_name"],
        property_address=row["property_address"],
        preferred_time=row["preferred_time"],
        assigned_technician_id=row["assigned_technician_id"],
        scheduled_start=datetime.fromisoformat(row["scheduled_start"]) if row["scheduled_start"] else None,
        estimated_duration_minutes=row["estimated_duration_minutes"],
        calendar_event_id=row["calendar_event_id"],
        ai_reasoning=row["ai_reasoning"],
        missing_information=json.loads(row["missing_information"]),
        recommended_action=row["recommended_action"],
        created_at=datetime.fromisoformat(row["created_at"]),
        updated_at=datetime.fromisoformat(row["updated_at"]),
    )


def create_work_order(payload: WorkOrderCreate) -> WorkOrder:
    created_at = now_utc()
    work_order_id = f"wo_{uuid4().hex[:8]}"
    triage = payload.triage
    with connect() as db:
        db.execute(
            """
            INSERT INTO work_orders (
                id, request_text, summary, category, required_skill, priority, status,
                customer_name, property_address, preferred_time, assigned_technician_id,
                scheduled_start, estimated_duration_minutes, calendar_event_id, ai_reasoning,
                missing_information, recommended_action, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                work_order_id,
                payload.request_text,
                triage.summary,
                triage.category,
                triage.required_skill,
                triage.priority,
                "triaged",
                payload.customer_name,
                payload.property_address,
                payload.preferred_time,
                None,
                None,
                triage.estimated_duration_minutes,
                None,
                triage.reasoning,
                json.dumps(triage.missing_information),
                triage.recommended_action,
                created_at.isoformat(),
                created_at.isoformat(),
            ),
        )
        db.commit()
    return get_work_order(work_order_id)


def list_work_orders() -> list[WorkOrder]:
    with connect() as db:
        rows = db.execute("SELECT * FROM work_orders ORDER BY created_at DESC").fetchall()
    return [row_to_work_order(row) for row in rows]


def get_work_order(work_order_id: str) -> WorkOrder:
    with connect() as db:
        row = db.execute("SELECT * FROM work_orders WHERE id = ?", (work_order_id,)).fetchone()
    if row is None:
        raise KeyError(work_order_id)
    return row_to_work_order(row)


def update_work_order(work_order_id: str, payload: WorkOrderUpdate) -> WorkOrder:
    current = get_work_order(work_order_id)
    data = payload.model_dump(exclude_unset=True)
    if not data:
        return current

    assignments = []
    values = []
    for key, value in data.items():
        column = {
            "assigned_technician_id": "assigned_technician_id",
            "scheduled_start": "scheduled_start",
            "calendar_event_id": "calendar_event_id",
            "status": "status",
        }[key]
        assignments.append(f"{column} = ?")
        values.append(value.isoformat() if isinstance(value, datetime) else value)

    assignments.append("updated_at = ?")
    values.append(now_utc().isoformat())
    values.append(work_order_id)

    with connect() as db:
        db.execute(f"UPDATE work_orders SET {', '.join(assignments)} WHERE id = ?", values)
        db.commit()
    return get_work_order(work_order_id)


def get_technicians() -> list[Technician]:
    return TECHNICIANS


def get_technician(technician_id: str) -> Technician:
    for technician in TECHNICIANS:
        if technician.id == technician_id:
            return technician
    raise KeyError(technician_id)


def save_notifications(notifications: list[Notification]) -> list[Notification]:
    with connect() as db:
        for notification in notifications:
            db.execute(
                """
                INSERT INTO notifications (
                    id, work_order_id, recipient_type, channel, subject, body, status, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    notification.id,
                    notification.work_order_id,
                    notification.recipient_type,
                    notification.channel,
                    notification.subject,
                    notification.body,
                    notification.status,
                    notification.created_at.isoformat(),
                ),
            )
        db.commit()
    return notifications


def list_notifications(work_order_id: str) -> list[Notification]:
    with connect() as db:
        rows = db.execute(
            "SELECT * FROM notifications WHERE work_order_id = ? ORDER BY created_at DESC",
            (work_order_id,),
        ).fetchall()
    return [
        Notification(
            id=row["id"],
            work_order_id=row["work_order_id"],
            recipient_type=row["recipient_type"],
            channel=row["channel"],
            subject=row["subject"],
            body=row["body"],
            status=row["status"],
            created_at=datetime.fromisoformat(row["created_at"]),
        )
        for row in rows
    ]

