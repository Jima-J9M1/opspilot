from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

from app.config import get_settings


SCOPES = [
    "https://www.googleapis.com/auth/calendar.events",
    "https://www.googleapis.com/auth/gmail.compose",
]


def get_google_credentials() -> Credentials:
    settings = get_settings()
    token_path = Path(settings.google_token_path)
    credentials_path = Path(settings.google_credentials_path)

    creds = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())

    if creds and creds.valid:
        return creds

    if not credentials_path.exists():
        raise FileNotFoundError(
            f"Google OAuth client file not found at {credentials_path}. "
            "Set GOOGLE_CREDENTIALS_PATH to your downloaded OAuth client JSON."
        )

    flow = InstalledAppFlow.from_client_secrets_file(str(credentials_path), SCOPES)
    creds = flow.run_local_server(port=0)
    token_path.write_text(creds.to_json(), encoding="utf-8")
    return creds
