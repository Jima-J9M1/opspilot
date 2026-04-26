import type { Notification, WorkOrder } from "@/lib/types";

type NotificationPreviewProps = {
  workOrder: WorkOrder | null;
  notifications: Notification[];
  loading: boolean;
  onGenerate: () => void;
};

export function NotificationPreview({ workOrder, notifications, loading, onGenerate }: NotificationPreviewProps) {
  return (
    <section className="rounded-lg border border-ink/10 bg-white p-5 shadow-soft">
      <h2 className="text-lg font-semibold">Notifications</h2>
      {!workOrder && <p className="mt-2 text-sm text-moss">Select and schedule a work order first.</p>}

      {workOrder && notifications.length === 0 && (
        <button
          type="button"
          className="focus-ring mt-4 rounded-md bg-ink px-4 py-2 text-sm font-semibold text-white hover:bg-moss disabled:opacity-60"
          onClick={onGenerate}
          disabled={loading || workOrder.status !== "scheduled"}
        >
          {loading ? "Generating..." : "Generate email drafts"}
        </button>
      )}

      <div className="mt-4 space-y-3">
        {notifications.map((notification) => (
          <article key={notification.id} className="rounded-md border border-ink/10 p-3">
            <div className="flex items-center justify-between gap-3">
              <p className="text-sm font-semibold capitalize">{notification.recipient_type}</p>
              <span className="rounded-full bg-mint px-2.5 py-1 text-xs font-semibold text-moss">
                {notification.status}
              </span>
            </div>
            <p className="mt-2 text-sm font-medium">{notification.subject}</p>
            <p className="mt-1 text-sm text-moss">{notification.body}</p>
          </article>
        ))}
      </div>
    </section>
  );
}

