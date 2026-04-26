"use client";

const samples = [
  "My kitchen sink is leaking under the cabinet and water is spreading. I am available tomorrow morning.",
  "The AC stopped working and the apartment is very hot. The tenant is asking for help today.",
  "There is a burning smell from an outlet in the bedroom and I am worried it may be unsafe.",
];

type RequestFormProps = {
  requestText: string;
  customerName: string;
  propertyAddress: string;
  preferredTime: string;
  loading: boolean;
  onRequestTextChange: (value: string) => void;
  onCustomerNameChange: (value: string) => void;
  onPropertyAddressChange: (value: string) => void;
  onPreferredTimeChange: (value: string) => void;
  onSubmit: () => void;
};

export function RequestForm(props: RequestFormProps) {
  return (
    <section className="rounded-lg border border-ink/10 bg-white p-5 shadow-soft">
      <div className="mb-4 flex items-start justify-between gap-4">
        <div>
          <h2 className="text-lg font-semibold">New maintenance request</h2>
          <p className="mt-1 text-sm text-moss">Submit the request exactly as a tenant might write it.</p>
        </div>
      </div>

      <div className="grid gap-3 md:grid-cols-3">
        <input
          className="focus-ring rounded-md border border-ink/15 px-3 py-2 text-sm"
          value={props.customerName}
          onChange={(event) => props.onCustomerNameChange(event.target.value)}
          placeholder="Customer name"
        />
        <input
          className="focus-ring rounded-md border border-ink/15 px-3 py-2 text-sm"
          value={props.propertyAddress}
          onChange={(event) => props.onPropertyAddressChange(event.target.value)}
          placeholder="Property or unit"
        />
        <input
          className="focus-ring rounded-md border border-ink/15 px-3 py-2 text-sm"
          value={props.preferredTime}
          onChange={(event) => props.onPreferredTimeChange(event.target.value)}
          placeholder="Preferred time"
        />
      </div>

      <textarea
        className="focus-ring mt-3 min-h-36 w-full rounded-md border border-ink/15 px-3 py-2 text-sm"
        value={props.requestText}
        onChange={(event) => props.onRequestTextChange(event.target.value)}
        placeholder="Describe the maintenance issue..."
      />

      <div className="mt-3 flex flex-wrap gap-2">
        {samples.map((sample, index) => (
          <button
            key={sample}
            type="button"
            className="focus-ring rounded-md border border-ink/10 bg-paper px-3 py-2 text-xs font-medium text-ink hover:bg-mint"
            onClick={() => props.onRequestTextChange(sample)}
          >
            Sample {index + 1}
          </button>
        ))}
      </div>

      <button
        type="button"
        className="focus-ring mt-4 rounded-md bg-ink px-4 py-2 text-sm font-semibold text-white hover:bg-moss disabled:cursor-not-allowed disabled:opacity-60"
        onClick={props.onSubmit}
        disabled={props.loading || props.requestText.trim().length < 5}
      >
        {props.loading ? "Triaging..." : "Run AI triage"}
      </button>
    </section>
  );
}

