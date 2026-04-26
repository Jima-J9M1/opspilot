from datetime import datetime, timedelta

from app.database import get_technicians
from app.schemas import TechnicianRecommendation, WorkOrder


def recommend_technician(work_order: WorkOrder) -> TechnicianRecommendation:
    technicians = get_technicians()
    required = work_order.required_skill.lower()

    matching = [
        technician
        for technician in technicians
        if required in [skill.lower() for skill in technician.skills]
        or (work_order.priority == "emergency" and "emergency" in [skill.lower() for skill in technician.skills])
    ]
    if not matching:
        matching = technicians

    def score(technician):
        skills = [skill.lower() for skill in technician.skills]
        emergency_penalty = 0 if work_order.priority != "emergency" or "emergency" in skills else 10
        return (emergency_penalty, technician.active_job_count)

    selected = sorted(matching, key=score)[0]
    first_window = selected.availability[0]
    scheduled_start = datetime.fromisoformat(first_window["start"])
    scheduled_end = scheduled_start + timedelta(minutes=work_order.estimated_duration_minutes)

    return TechnicianRecommendation(
        technician=selected,
        scheduled_start=scheduled_start,
        scheduled_end=scheduled_end,
        reason=(
            f"{selected.name} matches the required skill '{work_order.required_skill}' "
            f"and has {selected.active_job_count} active job(s)."
        ),
    )
