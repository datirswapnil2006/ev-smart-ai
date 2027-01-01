export function PriorityBadge({ priority }) {
  const styles = {
    Critical: "bg-rose-100 text-rose-800 border-rose-200",
    High: "bg-orange-100 text-orange-800 border-orange-200",
    Medium: "bg-amber-100 text-amber-800 border-amber-200",
    Low: "bg-emerald-100 text-emerald-800 border-emerald-200",
  };
  return (
    <span
      className={`inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold ${
        styles[priority] || "bg-slate-100 text-slate-700 border-slate-200"
      }`}
    >
      {priority}
    </span>
  );
}

export function StatusBadge({ status }) {
  const styles = {
    Open: "bg-blue-100 text-blue-800 border-blue-200",
    "In Progress": "bg-indigo-100 text-indigo-800 border-indigo-200",
    Resolved: "bg-emerald-100 text-emerald-800 border-emerald-200",
    Closed: "bg-slate-100 text-slate-700 border-slate-200",
  };
  return (
    <span
      className={`inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold ${
        styles[status] || "bg-slate-100 text-slate-700 border-slate-200"
      }`}
    >
      {status}
    </span>
  );
}

export function SentimentBadge({ sentiment }) {
  const styles = {
    Positive: "bg-emerald-50 text-emerald-700 border-emerald-200",
    Neutral: "bg-slate-100 text-slate-700 border-slate-200",
    Negative: "bg-rose-50 text-rose-700 border-rose-200",
  };
  return (
    <span
      className={`inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold ${
        styles[sentiment] || "bg-slate-100 text-slate-700 border-slate-200"
      }`}
    >
      {sentiment}
    </span>
  );
}
