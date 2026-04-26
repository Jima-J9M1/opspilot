# OpsPilot

OpsPilot is an AI field operations dispatcher for property maintenance teams. It turns messy tenant maintenance requests into structured work orders, recommends technicians, schedules appointments, and prepares notifications.

## Stack

- Frontend: Next.js, TypeScript, Tailwind CSS
- Backend: FastAPI, SQLite
- AI: Gemini API with mock fallback
- Integrations: Google Calendar and Gmail with mock-first services

## Local Setup

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

Open `http://localhost:3000`.

## Demo Flow

1. Submit a sample maintenance request.
2. Review the AI triage result.
3. Create a work order.
4. Match a technician.
5. Schedule the visit.
6. Generate customer and technician notifications.

## Demo Preparation

Use [docs/DEMO_PREP.md](docs/DEMO_PREP.md) for the recording script, sample scenarios, and final submission checklist.

## Notes

Calendar and Gmail services default to mock mode so the full workflow can be demonstrated before OAuth setup. Set real integration credentials later to replace the mock behavior.
