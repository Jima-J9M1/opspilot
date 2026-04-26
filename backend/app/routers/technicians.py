from fastapi import APIRouter

from app.database import get_technicians
from app.schemas import Technician

router = APIRouter(prefix="/api/technicians", tags=["technicians"])


@router.get("", response_model=list[Technician])
def list_technicians() -> list[Technician]:
    return get_technicians()

