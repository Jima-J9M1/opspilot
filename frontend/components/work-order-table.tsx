import type { WorkOrder } from "@/lib/types";
import { PriorityBadge, StatusBadge } from "./badge";

type WorkOrderTableProps = {
  workOrders: WorkOrder[];
  selectedId: string | null;
  onSelect: (workOrder: WorkOrder) => void;
};

export function WorkOrderTable({ workOrders, selectedId, onSelect }: WorkOrderTableProps) {
  return (
    <section className="rounded-lg border border-ink/10 bg-white p-5 shadow-soft">
      <div className="mb-4 flex items-center justify-between">
        <h2 className="text-lg font-semibold">Work orders</h2>
        <span className="text-sm text-moss">{workOrders.length} total</span>
      </div>

      <div className="space-y-3">
        {workOrders.length === 0 && <p className="text-sm text-moss">No work orders yet.</p>}
        {workOrders.map((workOrder) => (
          <button
            key={workOrder.id}
            type="button"
            className={`focus-ring w-full rounded-md border p-3 text-left transition ${
              selectedId === workOrder.id ? "border-clay bg-orange-50" : "border-ink/10 hover:bg-paper"
            }`}
            onClick={() => onSelect(workOrder)}
          >
            <div className="flex flex-wrap items-center justify-between gap-2">
              <p className="font-semibold">{workOrder.summary}</p>
              <div className="flex gap-2">
                <PriorityBadge priority={workOrder.priority} />
                <StatusBadge status={workOrder.status} />
              </div>
            </div>
            <p className="mt-2 text-sm text-moss">{workOrder.property_address}</p>
          </button>
        ))}
      </div>
    </section>
  );
}

