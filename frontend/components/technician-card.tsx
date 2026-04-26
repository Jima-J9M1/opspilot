import type { TechnicianRecommendation, WorkOrder } from "@/lib/types";

type TechnicianCardProps = {
  workOrder: WorkOrder | null;
  recommendation: TechnicianRecommendation | null;
  loading: boolean;
  onMatch: () => void;
  onSchedule: () => void;
};

export function TechnicianCard({ workOrder, recommendation, loading, onMatch, onSchedule }: TechnicianCardProps) {
  return (
    <section className="rounded-lg border border-ink/10 bg-white p-5 shadow-soft">
      <h2 className="text-lg font-semibold">Technician match</h2>
      {!workOrder && <p className="mt-2 text-sm text-moss">Select a work order to match a technician.</p>}

      {workOrder && !recommendation && (
        <button
          type="button"
          className="focus-ring mt-4 rounded-md bg-ink px-4 py-2 text-sm font-semibold text-white hover:bg-moss disabled:opacity-60"
          onClick={onMatch}
          disabled={loading}
        >
          {loading ? "Matching..." : "Recommend technician"}
        </button>
      )}

      {recommendation && (
        <div className="mt-4 rounded-md bg-paper p-4">
          <p className="text-sm font-semibold">{recommendation.technician.name}</p>
          <p className="mt-1 text-sm text-moss">{recommendation.reason}</p>
          <p className="mt-3 text-sm">
            <span className="font-semibold">Suggested time:</span>{" "}
            {new Date(recommendation.scheduled_start).toLocaleString()}
          </p>
          <div className="mt-3 flex flex-wrap gap-2">
            {recommendation.technician.skills.map((skill) => (
              <span key={skill} className="rounded-full bg-white px-2.5 py-1 text-xs font-semibold capitalize text-moss">
                {skill}
              </span>
            ))}
          </div>
          <button
            type="button"
            className="focus-ring mt-4 rounded-md bg-clay px-4 py-2 text-sm font-semibold text-white hover:bg-clay/90 disabled:opacity-60"
            onClick={onSchedule}
            disabled={loading || workOrder?.status === "scheduled"}
          >
            {workOrder?.status === "scheduled" ? "Scheduled" : loading ? "Scheduling..." : "Approve schedule"}
          </button>
        </div>
      )}
    </section>
  );
}

