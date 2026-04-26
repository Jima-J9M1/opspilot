# OpsPilot: AI Field Operations Dispatcher for Property Maintenance

## 1. Executive Summary

OpsPilot is an AI-powered field operations dispatcher for property maintenance teams. It automates the work normally handled by a human maintenance dispatcher: receiving tenant or customer maintenance requests, understanding the issue, prioritizing urgency, matching the job to the right technician, scheduling the visit, and sending follow-up communication.

The selected role is a **Field Operations Dispatcher** in the **property maintenance / home services industry**.

This role was chosen because dispatching is operationally critical, repetitive, time-sensitive, and expensive to perform manually. A dispatcher must constantly convert messy human messages into structured work orders, make urgency decisions, coordinate calendars, and keep multiple people informed. These workflows are ideal for an AI agent because they combine natural language understanding, structured decision-making, scheduling, and communication automation.

The goal of OpsPilot is not to build a generic chatbot. The goal is to build an AI agent that takes meaningful actions inside a real workflow.

## 2. Role and Industry Research

### 2.1 Industry Context

Property maintenance companies, landlords, facility managers, and home service operators frequently receive unstructured requests such as:

- "The kitchen sink has been leaking since yesterday."
- "The AC stopped working and the apartment is very hot."
- "The power keeps going off in one room."
- "The toilet is blocked and water is coming up."

These requests often arrive through phone calls, emails, forms, or messaging apps. A dispatcher or operations coordinator is responsible for turning those messages into actionable jobs.

### 2.2 Core Responsibilities of a Field Operations Dispatcher

A field operations dispatcher typically handles:

- Receiving service requests from customers, tenants, or internal teams.
- Understanding the issue and collecting missing information.
- Categorizing the issue by trade, such as plumbing, electrical, HVAC, appliance, or general maintenance.
- Assessing urgency and safety risk.
- Creating a work order with structured details.
- Selecting the best available technician based on skills, location, and availability.
- Scheduling an appointment.
- Communicating with the customer or tenant.
- Sending job details to the assigned technician.
- Monitoring open work orders and following up on overdue tasks.
- Escalating urgent or unresolved issues.

### 2.3 Pain Points in the Current Manual Workflow

- Requests are often vague or incomplete.
- Dispatchers spend time repeatedly asking the same follow-up questions.
- Urgent requests can be missed or delayed.
- Scheduling requires switching between tools.
- Customers and technicians need constant status updates.
- Small teams may not have a dedicated dispatcher available after hours.
- Manual work order creation is repetitive and error-prone.

## 3. Problem Statement

Small and mid-sized property maintenance teams need a faster, more reliable way to convert unstructured maintenance requests into scheduled, actionable work orders.

Manual dispatching slows down response time, creates communication gaps, and increases operational cost. An AI dispatcher can reduce this burden by understanding requests, prioritizing them, coordinating schedules, and generating communication automatically.

## 4. Proposed Solution

OpsPilot will act as an AI field operations dispatcher. Users will submit maintenance requests through a web interface. The AI agent will analyze the request, extract key information, classify the issue, determine priority, recommend follow-up questions if needed, match the request to a technician, and assist with scheduling and communication.

The user remains in control through the UI. The agent recommends and prepares actions, while the user can approve important steps such as scheduling a technician or sending a notification.

## 5. Target Users

Primary users:

- Property managers
- Maintenance coordinators
- Small home service operators
- Facility operations teams

Secondary users:

- Tenants or customers submitting requests
- Technicians receiving job details

## 6. Functional Breakdown

### 6.1 Request Intake

The system accepts a natural language maintenance request from a user. The request may include the issue description, property/unit information, tenant contact details, and preferred availability.

Example:

> "My kitchen sink is leaking under the cabinet. Water is spreading and I am worried it will damage the floor. I am available tomorrow morning."

### 6.2 AI Triage and Information Extraction

The AI agent converts the unstructured message into structured data:

- Issue category
- Required skill
- Priority level
- Safety risk
- Short summary
- Estimated job duration
- Missing information
- Recommended next action

Example output:

```json
{
  "category": "plumbing",
  "requiredSkill": "plumber",
  "priority": "high",
  "safetyRisk": "possible water damage",
  "summary": "Kitchen sink leaking under cabinet with water spreading",
  "estimatedDurationMinutes": 90,
  "missingInformation": [],
  "recommendedAction": "Schedule urgent plumbing visit"
}
```

### 6.3 Follow-Up Question Generation

If the original request is incomplete, the agent generates targeted follow-up questions.

Example:

- "Is water actively leaking right now?"
- "Which unit or apartment number is affected?"
- "Is the main water valve accessible?"

### 6.4 Work Order Creation

The system creates a work order containing:

- Request summary
- Category
- Priority
- Tenant/customer details
- Property/unit details
- Assigned technician
- Appointment time
- Status
- AI reasoning notes
- Communication history

### 6.5 Technician Matching

The system recommends a technician based on:

- Required skill
- Technician availability
- Current workload
- Service area
- Priority of the request

For the MVP, technician data will be stored locally in the application database. Each technician will have a profile with skills, availability windows, and current job count.

### 6.6 Scheduling

The user can approve a recommended time slot. Once approved, the backend creates a calendar event using the Google Calendar API.

The event includes:

- Work order title
- Technician name
- Customer or tenant details
- Issue summary
- Priority level
- Property address or unit
- Notes generated by the AI agent

### 6.7 Notifications

The agent prepares communication for both the customer and technician.

Customer notification example:

> Your maintenance request for the kitchen sink leak has been scheduled for tomorrow at 10:00 AM. A plumbing technician will visit your unit. If the leak becomes worse, please turn off the water valve if safe to do so.

Technician notification example:

> New high-priority plumbing job assigned: kitchen sink leak under cabinet with possible water damage. Estimated duration: 90 minutes. Please inspect supply lines, drain connections, and cabinet water damage.

The MVP will support either sending emails through the Gmail API or creating email drafts if sending permissions are not available during development.

### 6.8 Proactive Follow-Up

The system will periodically check for open or overdue work orders. If a job has not been updated after its scheduled time, the agent flags it for follow-up.

For local development, this can be implemented with a scheduled backend task. In a cloud deployment, this would be implemented with Google Cloud Scheduler triggering a backend endpoint.

## 7. Prioritized Workstreams

### Priority 1: Core AI Dispatch Workflow

This is the highest-impact workflow because it demonstrates the main value proposition.

Included features:

- Natural language request intake
- AI triage
- Structured work order generation
- Priority classification
- Follow-up question generation

### Priority 2: Technician Matching and Scheduling

This turns the agent from a passive assistant into an operational system.

Included features:

- Technician database
- Skill-based technician recommendation
- Availability-aware scheduling
- Calendar event creation

### Priority 3: Communication Automation

This saves time and makes the demo feel realistic.

Included features:

- Customer confirmation message
- Technician job brief
- Gmail API send or draft action

### Priority 4: Monitoring and Follow-Up

This shows proactive agent behavior.

Included features:

- Overdue work order detection
- Daily follow-up reminders
- Dashboard alerts

## 8. MVP Scope

The MVP will include:

- A responsive web dashboard.
- A maintenance request intake form.
- AI triage using Gemini API.
- Structured work order creation.
- Technician recommendation.
- Calendar scheduling through Google Calendar API.
- Email draft or send action through Gmail API.
- Work order status tracking.
- Basic scheduled follow-up for overdue jobs.

Out of scope for the initial MVP:

- Real-time technician GPS tracking.
- Payment processing.
- Multi-tenant organization management.
- Native mobile app.
- Advanced route optimization.
- Full production authentication and role-based access control.

## 9. User Workflow

### 9.1 New Maintenance Request

1. User opens the OpsPilot dashboard.
2. User enters a natural language maintenance request.
3. Backend sends the request to Gemini for triage.
4. Agent returns structured work order fields.
5. Frontend displays the proposed classification, priority, and next action.
6. User confirms or edits the generated work order.

### 9.2 Technician Assignment

1. Backend compares the required skill against technician profiles.
2. Backend checks technician availability and workload.
3. Agent recommends the best technician and time slot.
4. User approves the recommendation.

### 9.3 Scheduling and Communication

1. Backend creates a Google Calendar event.
2. Agent generates customer and technician messages.
3. User reviews and approves messages.
4. Backend sends or drafts emails through Gmail API.
5. Work order status changes to "Scheduled."

### 9.4 Follow-Up

1. Scheduled backend task checks open work orders.
2. If a scheduled job is overdue, the system flags it.
3. Agent generates a follow-up reminder.
4. Dashboard displays the overdue item.

## 10. High-Level Architecture

```text
React Frontend
    |
    | REST API
    v
Node.js / Express Backend
    |
    |-- Gemini Service
    |     - Triage
    |     - Follow-up questions
    |     - Message generation
    |
    |-- Work Order Service
    |     - Create/update work orders
    |     - Track statuses
    |
    |-- Technician Matching Service
    |     - Skill matching
    |     - Availability matching
    |
    |-- Google Calendar Service
    |     - Create schedule events
    |
    |-- Gmail Service
    |     - Send or draft notifications
    |
    |-- Scheduler Service
          - Check overdue work orders
          - Trigger follow-up reminders

Database
    - Work orders
    - Technicians
    - Scheduled events
    - Notification history
```

## 11. Frontend Technical Approach

Recommended frontend stack:

- React
- Vite
- Tailwind CSS
- Fetch or Axios for API requests

Main frontend pages/components:

- Dashboard overview
- New request form
- AI triage result panel
- Work order list
- Work order detail view
- Technician recommendation panel
- Schedule approval modal
- Notification preview modal

The frontend should make the agent's work visible. The user should be able to see what the AI understood, why it assigned a priority, what action it recommends, and what will happen after approval.

## 12. Backend Technical Approach

Recommended backend stack:

- Node.js
- Express
- SQLite or JSON file storage for MVP
- Google APIs Node.js client
- Gemini API SDK or direct REST API calls
- Node cron for local scheduled checks

Main backend modules:

- `routes/workOrders`
- `services/geminiService`
- `services/calendarService`
- `services/gmailService`
- `services/technicianMatcher`
- `services/schedulerService`
- `db/workOrders`
- `db/technicians`

## 13. Third-Party APIs and Integrations

### 13.1 Gemini API

Purpose:

- Understand natural language maintenance requests.
- Extract structured fields.
- Classify issue category and urgency.
- Generate follow-up questions.
- Generate customer and technician messages.

Reason for use:

- Free API key can be generated through Google AI Studio.
- Strong natural language reasoning capabilities.
- Suitable for structured JSON generation.

### 13.2 Google Calendar API

Purpose:

- Create scheduled maintenance appointments.
- Add technician and job details to calendar events.
- Support operational scheduling.

Reason for use:

- Directly supports the dispatcher's scheduling workflow.
- Has a free usable quota for small demo workloads.
- Easy to demonstrate in a video.

### 13.3 Gmail API

Purpose:

- Send or draft confirmation emails to customers.
- Send or draft job briefs to technicians.

Reason for use:

- Communication is a major part of dispatching.
- Email actions demonstrate that the AI agent can perform real operational work.

### 13.4 Google Cloud Scheduler

Purpose:

- Trigger proactive follow-up checks for overdue work orders.

Reason for use:

- Demonstrates proactive automation.
- Google Cloud Scheduler has an Always Free allowance suitable for a small demo.

For local development, this behavior can be simulated with a backend cron job.

## 14. Data Model

### 14.1 Work Order

```json
{
  "id": "wo_001",
  "requestText": "Kitchen sink is leaking under the cabinet.",
  "summary": "Kitchen sink leak under cabinet",
  "category": "plumbing",
  "requiredSkill": "plumber",
  "priority": "high",
  "status": "scheduled",
  "customerName": "Sample Tenant",
  "propertyAddress": "Unit 4B, Sample Apartment",
  "preferredTime": "Tomorrow morning",
  "assignedTechnicianId": "tech_001",
  "scheduledStart": "2026-04-27T10:00:00",
  "estimatedDurationMinutes": 90,
  "calendarEventId": "google_calendar_event_id",
  "aiReasoning": "Active leak may cause water damage, so this should be handled urgently.",
  "createdAt": "2026-04-26T12:00:00",
  "updatedAt": "2026-04-26T12:10:00"
}
```

### 14.2 Technician

```json
{
  "id": "tech_001",
  "name": "Dawit Alemu",
  "skills": ["plumbing", "general maintenance"],
  "serviceArea": "Addis Ababa",
  "availability": [
    {
      "start": "2026-04-27T09:00:00",
      "end": "2026-04-27T13:00:00"
    }
  ],
  "activeJobCount": 2
}
```

### 14.3 Notification

```json
{
  "id": "notif_001",
  "workOrderId": "wo_001",
  "recipientType": "customer",
  "channel": "email",
  "subject": "Maintenance visit scheduled",
  "body": "Your kitchen sink repair has been scheduled for tomorrow at 10:00 AM.",
  "status": "drafted",
  "createdAt": "2026-04-26T12:12:00"
}
```

## 15. AI Prompting Strategy

The backend will use task-specific prompts instead of one generic prompt.

### 15.1 Triage Prompt

The triage prompt will instruct Gemini to return strict JSON with:

- Category
- Required skill
- Priority
- Safety risk
- Summary
- Missing information
- Estimated duration
- Recommended next action
- Reasoning

### 15.2 Notification Prompt

The notification prompt will generate concise messages for:

- Customer confirmation
- Technician job brief
- Follow-up reminders

Messages should be professional, short, and action-oriented.

### 15.3 Guardrails

The AI should:

- Avoid making unsafe repair instructions.
- Escalate emergencies such as fire, gas smell, electrical hazard, or flooding.
- Ask for missing information when necessary.
- Keep user approval before scheduling or sending messages.
- Return structured JSON where required.

## 16. Meaningful Agent Actions

OpsPilot will automate meaningful actions, including:

- Creating structured work orders from unstructured text.
- Prioritizing requests.
- Recommending technicians.
- Creating Google Calendar events.
- Drafting or sending emails.
- Flagging overdue work orders.
- Generating follow-up reminders.

These actions demonstrate that the agent is doing operational work, not only answering questions.

## 17. Evaluation Against Assignment Criteria

### 17.1 Value Proposition

Property teams would pay for this because it saves dispatcher time, reduces missed requests, and speeds up response to urgent maintenance issues.

### 17.2 Automation Effectiveness

The agent handles a real operational workflow from request intake to scheduling and communication. It can reduce or replace a large portion of repetitive dispatcher work.

### 17.3 Technical Execution

The project includes both frontend and backend depth:

- Frontend dashboard for user control and visibility.
- Backend AI orchestration.
- Third-party API integrations.
- Persistent work order management.
- Scheduled follow-up logic.

### 17.4 Problem-Solving and Adaptability

The project is specific, practical, and built around real constraints. It avoids overly broad automation and focuses on a workflow that can be demonstrated end to end within the assignment timeline.

## 18. Demo Script

The final video demo will show:

1. The problem: property teams receive messy maintenance requests and must manually dispatch them.
2. The selected role: field operations dispatcher.
3. The user submitting a messy maintenance request.
4. The AI agent extracting structured details.
5. The AI agent assigning priority and category.
6. The AI agent recommending a technician.
7. The user approving the schedule.
8. A Google Calendar event being created.
9. Customer and technician messages being generated.
10. The dashboard showing the work order status.
11. A quick code walkthrough of the frontend, backend, Gemini integration, Calendar integration, and Gmail integration.

## 19. Implementation Plan

### Phase 1: Project Setup

- Initialize frontend and backend projects.
- Set up environment variables.
- Create mock technician data.
- Create basic work order storage.

### Phase 2: AI Triage

- Connect Gemini API.
- Build `/api/triage` endpoint.
- Return structured JSON.
- Display result in frontend.

### Phase 3: Work Order Management

- Build create/list/update endpoints.
- Add dashboard and work order detail UI.
- Store generated work orders.

### Phase 4: Technician Matching

- Add matching logic.
- Recommend technician and time slot.
- Display recommendation in UI.

### Phase 5: Calendar and Email Integrations

- Add Google Calendar event creation.
- Add Gmail draft/send functionality.
- Add notification preview UI.

### Phase 6: Proactive Follow-Up

- Add scheduled overdue work order check.
- Display alerts on dashboard.
- Generate follow-up message through Gemini.

## 20. Risks and Mitigations

| Risk | Mitigation |
| --- | --- |
| Google OAuth setup takes longer than expected | Implement mock mode plus document real API path; prioritize at least one live integration |
| Gemini returns invalid JSON | Use strict prompting, JSON schema validation, and fallback parsing |
| Scope becomes too large | Keep MVP focused on request intake, triage, technician matching, calendar, and email |
| Calendar/Gmail permissions are hard to demo | Use one personal test account and show draft creation if sending is restricted |
| Free tier limits | Keep demo usage low and cache repeated test examples |

## 21. Success Metrics

The MVP is successful if it can:

- Convert a messy maintenance request into a structured work order.
- Correctly classify issue category and urgency.
- Recommend a suitable technician.
- Create or simulate a real scheduled appointment.
- Generate customer and technician communication.
- Show the full workflow through a usable web dashboard.

## 22. Conclusion

OpsPilot demonstrates a practical AI agent that performs valuable operational work in a specific industry. It is narrow enough to build within the assignment timeline, but valuable enough to show real business potential.

The project highlights full stack capability through a responsive frontend, backend orchestration, AI reasoning, third-party API integrations, persistent work order tracking, and proactive automation.

