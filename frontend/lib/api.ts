import type { Notification, TechnicianRecommendation, TriageResult, WorkOrder } from "./types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers || {}),
    },
  });

  if (!response.ok) {
    const message = await response.text();
    throw new Error(message || `Request failed with ${response.status}`);
  }

  return response.json() as Promise<T>;
}

export function triageRequest(payload: {
  request_text: string;
  customer_name: string;
  property_address: string;
  preferred_time: string;
}) {
  return request<TriageResult>("/api/work-orders/triage", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function createWorkOrder(payload: {
  request_text: string;
  customer_name: string;
  property_address: string;
  preferred_time: string;
  triage: TriageResult;
}) {
  return request<WorkOrder>("/api/work-orders", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function listWorkOrders() {
  return request<WorkOrder[]>("/api/work-orders");
}

export function matchTechnician(workOrderId: string) {
  return request<TechnicianRecommendation>(`/api/work-orders/${workOrderId}/match-technician`, {
    method: "POST",
  });
}

export function scheduleWorkOrder(workOrderId: string, technicianId: string, scheduledStart: string) {
  return request<{ work_order: WorkOrder; calendar_event_id: string; calendar_url: string }>(
    `/api/work-orders/${workOrderId}/schedule`,
    {
      method: "POST",
      body: JSON.stringify({ technician_id: technicianId, scheduled_start: scheduledStart }),
    },
  );
}

export function createNotifications(workOrderId: string) {
  return request<{ notifications: Notification[] }>(`/api/work-orders/${workOrderId}/notifications`, {
    method: "POST",
  });
}

export function checkOverdue() {
  return request<{ overdue_count: number }>("/api/scheduler/check-overdue", { method: "POST" });
}

