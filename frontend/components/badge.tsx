import type { Priority, Status } from "@/lib/types";

const priorityClasses: Record<Priority, string> = {
  low: "bg-mint text-moss",
  medium: "bg-amber-100 text-amber-800",
  high: "bg-orange-100 text-orange-800",
  emergency: "bg-red-100 text-red-800",
};

const statusClasses: Record<Status, string> = {
  new: "bg-slate-100 text-slate-700",
  triaged: "bg-blue-100 text-blue-800",
  scheduled: "bg-emerald-100 text-emerald-800",
  overdue: "bg-red-100 text-red-800",
  completed: "bg-zinc-100 text-zinc-700",
};

export function PriorityBadge({ priority }: { priority: Priority }) {
  return (
    <span className={`rounded-full px-2.5 py-1 text-xs font-semibold capitalize ${priorityClasses[priority]}`}>
      {priority}
    </span>
  );
}

export function StatusBadge({ status }: { status: Status }) {
  return (
    <span className={`rounded-full px-2.5 py-1 text-xs font-semibold capitalize ${statusClasses[status]}`}>
      {status}
    </span>
  );
}

