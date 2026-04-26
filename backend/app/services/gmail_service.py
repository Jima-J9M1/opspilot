import base64
from datetime import timezone
from email.message import EmailMessage
from uuid import uuid4

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from app.config import get_settings
from app.database import now_utc
from app.schemas import Notification, WorkOrder
from app.services.gemini_service import generate_notifications
from app.services.google_auth import get_google_credentials


def _create_gmail_draft(subject: str, body: str, recipient: str) -> str:
    creds = get_google_credentials()
    service = build("gmail", "v1", credentials=creds)
    if recipient == "me":
        recipient = service.users().getProfile(userId="me").execute()["emailAddress"]

    message = EmailMessage()
    message.set_content(body)
    message["To"] = recipient
    message["From"] = "me"
    message["Subject"] = subject

    encoded = base64.urlsafe_b64encode(message.as_bytes()).decode("utf-8")
    draft = service.users().drafts().create(userId="me", body={"message": {"raw": encoded}}).execute()
    return draft["id"]


def create_notifications(work_order: WorkOrder, technician_name: str) -> list[Notification]:
    settings = get_settings()
    customer_body, technician_body = generate_notifications(work_order, technician_name)
    created_at = now_utc().astimezone(timezone.utc)
    customer_subject = f"Maintenance visit scheduled: {work_order.summary}"
    technician_subject = f"New job assigned: {work_order.summary}"

    status = "mocked"
    if not settings.mock_integrations:
        # For the MVP demo we create real Gmail drafts instead of sending emails.
        # The sample recipients are intentionally your own mailbox unless you add real addresses later.
        try:
            _create_gmail_draft(customer_subject, customer_body, settings.gmail_draft_to)
            _create_gmail_draft(technician_subject, technician_body, settings.gmail_draft_to)
        except HttpError as error:
            raise RuntimeError(
                "Gmail draft creation failed. Confirm the Gmail API is enabled in your Google Cloud project "
                "and that your OAuth token includes the gmail.compose scope."
            ) from error
        status = "drafted"

    return [
        Notification(
            id=f"notif_{uuid4().hex[:8]}",
            work_order_id=work_order.id,
            recipient_type="customer",
            channel="email",
            subject=customer_subject,
            body=customer_body,
            status=status,
            created_at=created_at,
        ),
        Notification(
            id=f"notif_{uuid4().hex[:8]}",
            work_order_id=work_order.id,
            recipient_type="technician",
            channel="email",
            subject=technician_subject,
            body=technician_body,
            status=status,
            created_at=created_at,
        ),
    ]
