from datetime import datetime, timezone

from app.database import list_work_orders, update_work_order
from app.schemas import WorkOrderUpdate


def mark_overdue_work_orders() -> int:
    count = 0
    now = datetime.now(timezone.utc)
    for work_order in list_work_orders():
        scheduled = work_order.scheduled_start
        if work_order.status == "scheduled" and scheduled and scheduled.astimezone(timezone.utc) < now:
            update_work_order(work_order.id, WorkOrderUpdate(status="overdue"))
            count += 1
    return count

