import type { TriageResult } from "@/lib/types";
import { PriorityBadge } from "./badge";

type TriagePanelProps = {
  triage: TriageResult | null;
  onCreate: () => void;
  loading: boolean;
};

export function TriagePanel({ triage, onCreate, loading }: TriagePanelProps) {
  if (!triage) {
    return (
      <section className="rounded-lg border border-dashed border-ink/20 bg-white p-5">
        <h2 className="text-lg font-semibold">AI triage</h2>
        <p className="mt-2 text-sm text-moss">The structured dispatch plan will appear here after triage.</p>
      </section>
    );
  }

  return (
    <section className="rounded-lg border border-ink/10 bg-white p-5 shadow-soft">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h2 className="text-lg font-semibold">{triage.summary}</h2>
        <PriorityBadge priority={triage.priority} />
      </div>

      <div className="mt-4 grid gap-3 text-sm md:grid-cols-2">
        <Detail label="Category" value={triage.category} />
        <Detail label="Required skill" value={triage.required_skill} />
        <Detail label="Safety risk" value={triage.safety_risk} />
        <Detail label="Duration" value={`${triage.estimated_duration_minutes} minutes`} />
      </div>

      <div className="mt-4 rounded-md bg-paper p-3 text-sm">
        <p className="font-semibold">Recommended action</p>
        <p className="mt-1 text-moss">{triage.recommended_action}</p>
      </div>

      <div className="mt-3 rounded-md bg-paper p-3 text-sm">
        <p className="font-semibold">AI reasoning</p>
        <p className="mt-1 text-moss">{triage.reasoning}</p>
      </div>

      {triage.missing_information.length > 0 && (
        <div className="mt-3 rounded-md bg-amber-50 p-3 text-sm text-amber-900">
          <p className="font-semibold">Missing information</p>
          <ul className="mt-1 list-disc pl-5">
            {triage.missing_information.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </div>
      )}

      <button
        type="button"
        className="focus-ring mt-4 rounded-md bg-clay px-4 py-2 text-sm font-semibold text-white hover:bg-clay/90 disabled:cursor-not-allowed disabled:opacity-60"
        onClick={onCreate}
        disabled={loading}
      >
        {loading ? "Creating..." : "Create work order"}
      </button>
    </section>
  );
}

function Detail({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-md border border-ink/10 p-3">
      <p className="text-xs font-semibold uppercase text-moss">{label}</p>
      <p className="mt-1 font-medium capitalize">{value}</p>
    </div>
  );
}

