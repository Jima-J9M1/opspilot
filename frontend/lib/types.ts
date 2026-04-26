export type Priority = "low" | "medium" | "high" | "emergency";
export type Status = "new" | "triaged" | "scheduled" | "overdue" | "completed";

export type TriageResult = {
  category: string;
  required_skill: string;
  priority: Priority;
  safety_risk: string;
  summary: string;
  estimated_duration_minutes: number;
  missing_information: string[];
  recommended_action: string;
  reasoning: string;
};

export type WorkOrder = {
  id: string;
  request_text: string;
  summary: string;
  category: string;
  required_skill: string;
  priority: Priority;
  status: Status;
  customer_name: string;
  property_address: string;
  preferred_time: string;
  assigned_technician_id: string | null;
  scheduled_start: string | null;
  estimated_duration_minutes: number;
  calendar_event_id: string | null;
  ai_reasoning: string;
  missing_information: string[];
  recommended_action: string;
  created_at: string;
  updated_at: string;
};

export type Technician = {
  id: string;
  name: string;
  skills: string[];
  service_area: string;
  availability: Array<{ start: string; end: string }>;
  active_job_count: number;
};

export type TechnicianRecommendation = {
  technician: Technician;
  scheduled_start: string;
  scheduled_end: string;
  reason: string;
};

export type Notification = {
  id: string;
  work_order_id: string;
  recipient_type: "customer" | "technician";
  channel: "email";
  subject: string;
  body: string;
  status: "drafted" | "sent" | "mocked";
  created_at: string;
};

