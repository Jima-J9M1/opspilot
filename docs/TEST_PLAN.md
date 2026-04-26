# OpsPilot Test Plan

## Running Servers

Backend:

```bash
cd backend
.venv/bin/python -m uvicorn app.main:app --port 8000
```

Frontend:

```bash
cd frontend
npm run dev -- --port 3001
```

Open:

```text
http://localhost:3001
```

## Automated API Smoke Test

Run this from the project root:

```bash
python3 scripts/test_api_flow.py
```

The test verifies:

- Backend health endpoint
- AI/mock triage
- Work order creation
- Technician matching
- Mock scheduling
- Mock notification generation
- Overdue check endpoint

Expected result:

- Plumbing leak routes to a plumbing technician.
- HVAC issue routes to an HVAC technician.
- Electrical burning smell routes to an emergency-capable technician.
- Each flow creates two notifications.

## Manual UI Test Flow

### 1. Plumbing Leak

1. Click `Sample 1`.
2. Click `Run AI triage`.
3. Confirm the result shows:
   - Priority: `high`
   - Category/skill: `plumbing`
   - Safety risk mentions water damage
4. Click `Create work order`.
5. Select the new work order if it is not already selected.
6. Click `Recommend technician`.
7. Confirm the recommended technician is a plumbing-capable technician.
8. Click `Approve schedule`.
9. Confirm status changes to `scheduled`.
10. Click `Generate email drafts`.
11. Confirm two notifications appear:
    - Customer email
    - Technician email

### 2. HVAC Failure

1. Click `Sample 2`.
2. Run triage.
3. Confirm the result shows:
   - Category/skill: `hvac`
   - Priority: `high`
4. Create the work order.
5. Recommend technician.
6. Confirm the recommended technician is HVAC-capable.
7. Schedule and generate notifications.

### 3. Electrical Hazard

1. Click `Sample 3`.
2. Run triage.
3. Confirm the result shows:
   - Priority: `emergency`
   - Category/skill: `electrical`
   - Safety risk mentions electrical fire or shock hazard
4. Create the work order.
5. Recommend technician.
6. Confirm the recommended technician is emergency-capable.
7. Schedule and generate notifications.

## Overdue Check

1. Click `Check overdue`.
2. Confirm a success message appears.
3. For current sample data, expected result is usually `0 overdue work order(s) flagged`.

## Build Verification

Frontend:

```bash
cd frontend
npm run build
```

Backend:

```bash
python3 -m compileall backend/app
```

