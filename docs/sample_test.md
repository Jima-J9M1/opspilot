# OpsPilot Demo Preparation Guide

## 1. Demo Goal

Show that OpsPilot is not a generic chatbot. It is an AI operations agent that can:

- Understand messy maintenance requests.
- Convert them into structured work orders.
- Prioritize urgency.
- Recommend the right technician.
- Create a real Google Calendar event.
- Create real Gmail notification drafts.
- Track the work order in a dashboard.

## 2. Before Recording

### Check Environment

Confirm `backend/.env.local` has:

```bash
GEMINI_API_KEY=your_key
GEMINI_MODEL=gemini-2.5-flash
DATABASE_PATH=./opspilot.db
MOCK_INTEGRATIONS=false
FRONTEND_ORIGIN=http://localhost:3000
GOOGLE_CREDENTIALS_PATH=./google_credentials.json
GOOGLE_TOKEN_PATH=./google_token.json
GOOGLE_CALENDAR_ID=primary
GMAIL_DRAFT_TO=me
```

Do not show this file in the video because it contains secrets.

### Start Backend

```bash
cd backend
.venv/bin/python -m uvicorn app.main:app --reload --port 8000
```

### Start Frontend

Use port `3001` if `3000` is busy:

```bash
cd frontend
npm run dev -- --port 3001
```

Open:

```text
http://localhost:3001
```

### Confirm Real Integrations

Run:

```bash
python3 scripts/test_api_flow.py
```

Note: this script creates work orders and can create real actions if `MOCK_INTEGRATIONS=false`. For the final recording, it is better to use the UI manually.

## 3. Recommended Demo Scenario

Use the emergency electrical example because it shows the most value:

```text
There is a burning smell from an outlet in the bedroom and I am worried it may be unsafe.
```

Why this example is strong:

- Gemini should classify it as an emergency.
- The agent identifies electrical/fire risk.
- Technician matching should choose an emergency-capable technician.
- Calendar scheduling creates a real event.
- Gmail drafts show real outbound communication.

## 4. Main UI Demo Flow

### Step 1: Introduce the Problem

Say:

> Property maintenance teams receive vague, urgent requests from tenants. A human dispatcher has to understand the issue, decide urgency, assign the right technician, schedule the visit, and communicate with both the tenant and technician. OpsPilot automates that workflow.

### Step 2: Submit a Messy Request

In the dashboard:

1. Click `Sample 3`.
2. Confirm the request text says:

```text
There is a burning smell from an outlet in the bedroom and I am worried it may be unsafe.
```

Say:

> This is intentionally written like a real tenant message, not structured form data.

### Step 3: Run AI Triage

Click:

```text
Run AI triage
```

Expected result:

- Priority: `emergency`
- Category/skill: `electrical` or `emergency`
- Safety risk mentions electrical fire or shock hazard.
- Recommended action says to dispatch an emergency electrician.

Say:

> Gemini converts the unstructured message into structured dispatch data: category, priority, safety risk, estimated duration, missing information, and recommended action.

### Step 4: Create Work Order

Click:

```text
Create work order
```

Expected result:

- New work order appears in the work order list.
- Status is `triaged`.
- Priority badge is visible.

Say:

> The agent has now created an operational record that the team can track.

### Step 5: Recommend Technician

Click:

```text
Recommend technician
```

Expected result:

- Technician should be emergency-capable.
- Example expected technician:

```text
Hana Tesfaye
Skills: plumbing, electrical, emergency
```

Say:

> The matching logic considers required skill, emergency capability, availability, and workload.

### Step 6: Approve Schedule

Click:

```text
Approve schedule
```

Expected result:

- Work order status changes to `scheduled`.
- Backend creates a real Google Calendar event.

Show:

- Open Google Calendar.
- Show the new event.
- Show event details such as title, location, technician, category, and AI reasoning.

Say:

> This is the first meaningful action: the agent did not just recommend a schedule, it created a real calendar event.

### Step 7: Generate Gmail Drafts

Click:

```text
Generate email drafts
```

Expected result:

- Two notification cards appear:
  - Customer email
  - Technician email
- Status should be `drafted`.

Show:

- Open Gmail.
- Go to Drafts.
- Show the generated draft emails.

Say:

> The agent also prepares the communication. For safety in this MVP, I create Gmail drafts instead of sending automatically, so the dispatcher remains in control.

### Step 8: Check Overdue

Click:

```text
Check overdue
```

Expected result:

```text
0 overdue work order(s) flagged.
```

Say:

> The backend also includes a proactive follow-up endpoint. In production this would be triggered by Google Cloud Scheduler.

## 5. Secondary Examples

Use these only if you have time.

### Plumbing Example

```text
My kitchen sink is leaking under the cabinet and water is spreading. I am available tomorrow morning.
```

Expected:

- Priority: `high`
- Skill: `plumbing`
- Risk: water damage
- Technician: plumbing-capable

### HVAC Example

```text
The AC stopped working and the apartment is very hot. The tenant is asking for help today.
```

Expected:

- Priority: `high`
- Skill: `hvac`
- Risk: heat discomfort or habitability issue
- Technician: HVAC-capable

## 6. Code Walkthrough Order

Keep the code walkthrough short and focused.

### Frontend

Show:

- `frontend/app/page.tsx`
- `frontend/components/request-form.tsx`
- `frontend/components/triage-panel.tsx`
- `frontend/components/technician-card.tsx`
- `frontend/components/notification-preview.tsx`
- `frontend/lib/api.ts`

Say:

> The frontend is a single operational dashboard. It keeps the dispatcher in control while making the agent's reasoning and actions visible.

### Backend

Show:

- `backend/app/main.py`
- `backend/app/routers/work_orders.py`
- `backend/app/services/gemini_service.py`
- `backend/app/services/technician_matcher.py`
- `backend/app/services/calendar_service.py`
- `backend/app/services/gmail_service.py`
- `backend/app/services/google_auth.py`
- `backend/app/database.py`

Say:

> The backend orchestrates the agent workflow: triage, persistence, matching, scheduling, notifications, and follow-up.

### Integration Files

Show these, but do not show secrets:

- `backend/.env.example`
- `docs/INTEGRATIONS.md`

Say:

> The real secrets are kept in local environment files and ignored by git.

## 7. Demo Timing

Suggested 7-10 minute structure:

1. Problem and role choice: 1 minute
2. Architecture overview: 1 minute
3. Live UI workflow: 3-4 minutes
4. Calendar/Gmail proof: 1-2 minutes
5. Code walkthrough: 2 minutes
6. Tradeoffs and next steps: 30 seconds

## 8. What To Mention As Tradeoffs

Say:

> I intentionally kept the MVP focused. I did not build GPS tracking, payments, multi-tenant permissions, or advanced routing. The goal was to prove one valuable end-to-end workflow deeply instead of building a broad shallow demo.

Mention:

- Gmail creates drafts instead of sending automatically for safety.
- Google Cloud Scheduler can trigger the overdue endpoint in production.
- Technician data is local for the MVP, but could later come from a workforce management system.
- SQLite is enough for the demo, but Postgres would be better for production.

## 9. If Something Fails During Recording

### Gemini Fails

Say:

> The backend has a mock fallback for demo reliability, but the live Gemini integration is configured through the backend environment.

### Calendar Fails

Check:

- `MOCK_INTEGRATIONS=false`
- Calendar API is enabled.
- `google_token.json` exists.
- OAuth token includes calendar scope.

### Gmail Fails

Check:

- Gmail API is enabled.
- `google_token.json` exists.
- OAuth token includes Gmail compose scope.
- `GMAIL_DRAFT_TO=me` or a valid email address.

If scopes changed, delete:

```bash
backend/google_token.json
```

Then rerun:

```bash
cd backend
.venv/bin/python scripts/google_oauth_setup.py
```

## 10. Final Submission Checklist

Submit:

- Source code
- `README.md`
- `docs/AI_AUTOMATION_ASSIGNMENT_SRS.md`
- `docs/INTEGRATIONS.md`
- `docs/TEST_PLAN.md`
- Demo video

Do not submit:

- `backend/.env.local`
- `backend/google_credentials.json`
- `backend/google-auth-client-secret.json`
- `backend/google_token.json`
- `frontend/.env.local`
- `node_modules/`
- `.venv/`
- `.next/`

