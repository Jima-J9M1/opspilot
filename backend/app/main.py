from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import init_db
from app.routers import technicians, work_orders
from app.services.scheduler_service import mark_overdue_work_orders


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="OpsPilot API", version="0.1.0", lifespan=lifespan)

settings = get_settings()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin, "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(work_orders.router)
app.include_router(technicians.router)


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "opspilot-api"}


@app.post("/api/scheduler/check-overdue")
def check_overdue():
    return {"overdue_count": mark_overdue_work_orders()}
