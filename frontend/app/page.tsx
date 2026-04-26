"use client";

import { useEffect, useMemo, useState } from "react";
import { NotificationPreview } from "@/components/notification-preview";
import { RequestForm } from "@/components/request-form";
import { TechnicianCard } from "@/components/technician-card";
import { TriagePanel } from "@/components/triage-panel";
import { WorkOrderTable } from "@/components/work-order-table";
import {
  checkOverdue,
  createNotifications,
  createWorkOrder,
  listWorkOrders,
  matchTechnician,
  scheduleWorkOrder,
  triageRequest,
} from "@/lib/api";
import type { Notification, TechnicianRecommendation, TriageResult, WorkOrder } from "@/lib/types";

export default function Home() {
  const [requestText, setRequestText] = useState("");
  const [customerName, setCustomerName] = useState("Sample Tenant");
  const [propertyAddress, setPropertyAddress] = useState("Unit 4B, Sample Apartment");
  const [preferredTime, setPreferredTime] = useState("Tomorrow morning");
  const [triage, setTriage] = useState<TriageResult | null>(null);
  const [workOrders, setWorkOrders] = useState<WorkOrder[]>([]);
  const [selected, setSelected] = useState<WorkOrder | null>(null);
  const [recommendation, setRecommendation] = useState<TechnicianRecommendation | null>(null);
  const [notifications, setNotifications] = useState<Notification[]>([]);
  const [loading, setLoading] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);

  const selectedFresh = useMemo(
    () => workOrders.find((workOrder) => workOrder.id === selected?.id) || selected,
    [selected, workOrders],
  );

  async function refreshWorkOrders() {
    const data = await listWorkOrders();
    setWorkOrders(data);
    if (selected) {
      setSelected(data.find((workOrder) => workOrder.id === selected.id) || selected);
    }
  }

  useEffect(() => {
    refreshWorkOrders().catch((caught: Error) => setError(caught.message));
  }, []);

  async function runTriage() {
    setError(null);
    setNotice(null);
    setLoading("triage");
    try {
      const result = await triageRequest({
        request_text: requestText,
        customer_name: customerName,
        property_address: propertyAddress,
        preferred_time: preferredTime,
      });
      setTriage(result);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Triage failed");
    } finally {
      setLoading(null);
    }
  }

  async function handleCreateWorkOrder() {
    if (!triage) return;
    setError(null);
    setLoading("create");
    try {
      const workOrder = await createWorkOrder({
        request_text: requestText,
        customer_name: customerName,
        property_address: propertyAddress,
        preferred_time: preferredTime,
        triage,
      });
      await refreshWorkOrders();
      setSelected(workOrder);
      setRecommendation(null);
      setNotifications([]);
      setNotice("Work order created.");
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Work order creation failed");
    } finally {
      setLoading(null);
    }
  }

  async function handleMatch() {
    if (!selectedFresh) return;
    setError(null);
    setLoading("match");
    try {
      const result = await matchTechnician(selectedFresh.id);
      setRecommendation(result);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Technician match failed");
    } finally {
      setLoading(null);
    }
  }

  async function handleSchedule() {
    if (!selectedFresh || !recommendation) return;
    setError(null);
    setLoading("schedule");
    try {
      const result = await scheduleWorkOrder(
        selectedFresh.id,
        recommendation.technician.id,
        recommendation.scheduled_start,
      );
      await refreshWorkOrders();
      setSelected(result.work_order);
      setNotice("Schedule approved and mock calendar event created.");
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Scheduling failed");
    } finally {
      setLoading(null);
    }
  }

  async function handleNotifications() {
    if (!selectedFresh) return;
    setError(null);
    setLoading("notifications");
    try {
      const result = await createNotifications(selectedFresh.id);
      setNotifications(result.notifications);
      setNotice("Email drafts generated in mock mode.");
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Notification generation failed");
    } finally {
      setLoading(null);
    }
  }

  async function handleOverdueCheck() {
    setError(null);
    setLoading("overdue");
    try {
      const result = await checkOverdue();
      await refreshWorkOrders();
      setNotice(`${result.overdue_count} overdue work order(s) flagged.`);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Overdue check failed");
    } finally {
      setLoading(null);
    }
  }

  return (
    <main className="min-h-screen px-4 py-6 md:px-8">
      <div className="mx-auto max-w-7xl">
        <header className="mb-6 flex flex-col gap-4 border-b border-ink/10 pb-5 md:flex-row md:items-end md:justify-between">
          <div>
            <p className="text-sm font-semibold uppercase tracking-wide text-clay">OpsPilot</p>
            <h1 className="mt-2 text-3xl font-bold">AI field operations dispatcher</h1>
            <p className="mt-2 max-w-2xl text-sm text-moss">
              Convert messy maintenance requests into triaged work orders, technician matches, schedules, and email drafts.
            </p>
          </div>
          <button
            type="button"
            className="focus-ring rounded-md border border-ink/15 bg-white px-4 py-2 text-sm font-semibold hover:bg-mint disabled:opacity-60"
            onClick={handleOverdueCheck}
            disabled={loading === "overdue"}
          >
            {loading === "overdue" ? "Checking..." : "Check overdue"}
          </button>
        </header>

        {error && <div className="mb-4 rounded-md bg-red-50 p-3 text-sm font-medium text-red-800">{error}</div>}
        {notice && <div className="mb-4 rounded-md bg-mint p-3 text-sm font-medium text-moss">{notice}</div>}

        <div className="grid gap-5 lg:grid-cols-[1.1fr_0.9fr]">
          <div className="space-y-5">
            <RequestForm
              requestText={requestText}
              customerName={customerName}
              propertyAddress={propertyAddress}
              preferredTime={preferredTime}
              loading={loading === "triage"}
              onRequestTextChange={setRequestText}
              onCustomerNameChange={setCustomerName}
              onPropertyAddressChange={setPropertyAddress}
              onPreferredTimeChange={setPreferredTime}
              onSubmit={runTriage}
            />
            <TriagePanel triage={triage} onCreate={handleCreateWorkOrder} loading={loading === "create"} />
            <WorkOrderTable
              workOrders={workOrders}
              selectedId={selectedFresh?.id || null}
              onSelect={(workOrder) => {
                setSelected(workOrder);
                setRecommendation(null);
                setNotifications([]);
              }}
            />
          </div>

          <div className="space-y-5">
            <TechnicianCard
              workOrder={selectedFresh}
              recommendation={recommendation}
              loading={loading === "match" || loading === "schedule"}
              onMatch={handleMatch}
              onSchedule={handleSchedule}
            />
            <NotificationPreview
              workOrder={selectedFresh}
              notifications={notifications}
              loading={loading === "notifications"}
              onGenerate={handleNotifications}
            />
          </div>
        </div>
      </div>
    </main>
  );
}

