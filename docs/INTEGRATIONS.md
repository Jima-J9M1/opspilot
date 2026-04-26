# Integration Status

## Live in Current MVP

- FastAPI backend
- SQLite work order storage
- Mock-safe Gemini triage flow
- Technician matching
- Mock Calendar event creation
- Mock Gmail notification drafts
- Overdue work order check endpoint
- Next.js dashboard

## Real Integration Setup

Set this in `backend/.env.local`:

```bash
MOCK_INTEGRATIONS=false
GOOGLE_CREDENTIALS_PATH=./google_credentials.json
GOOGLE_TOKEN_PATH=./google_token.json
GOOGLE_CALENDAR_ID=primary
```

Then run OAuth once:

```bash
cd backend
.venv/bin/python scripts/google_oauth_setup.py
```

The OAuth token must include:

- Google Calendar event creation
- Gmail draft creation

Enable these APIs in the same Google Cloud project as your OAuth client:

- Google Calendar API
- Gmail API

## Gemini Setup

Add a key to `backend/.env.local`:

```bash
GEMINI_API_KEY=your_google_ai_studio_key
```

## Current Behavior

When `MOCK_INTEGRATIONS=false`:

- Scheduling creates a real Google Calendar event.
- Notifications create real Gmail drafts.
- The app still stores the resulting work order and notification history in SQLite.

When `MOCK_INTEGRATIONS=true`:

- Calendar and Gmail actions return mock IDs so the demo can run without OAuth.
