import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.services.google_auth import get_google_credentials


if __name__ == "__main__":
    creds = get_google_credentials()
    print("Google OAuth token ready.")
    print(f"Scopes: {', '.join(creds.scopes or [])}")
