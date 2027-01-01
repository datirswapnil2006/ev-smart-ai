import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { ArrowLeft, Save } from "lucide-react";
import { ticketsAPI } from "../services/api";
import { PriorityBadge, SentimentBadge, StatusBadge } from "../components/Badges";
import { useToast } from "../context/ToastContext";

export default function TicketDetailPage() {
  const { id } = useParams();
  const navigate = useNavigate();
  const { addToast } = useToast();

  const [ticket, setTicket] = useState(null);
  const [status, setStatus] = useState("");
  const [priority, setPriority] = useState("");
  const [adminNotes, setAdminNotes] = useState("");
  const [saving, setSaving] = useState(false);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    ticketsAPI
      .get(id)
      .then((t) => {
        setTicket(t);
        setStatus(t.status);
        setPriority(t.priority);
        setAdminNotes(t.admin_notes || "");
      })
      .catch(() => addToast("Ticket not found.", "error"))
      .finally(() => setLoading(false));
  }, [id]);

  const handleSave = async (e) => {
    e.preventDefault();
    setSaving(true);
    try {
      const updated = await ticketsAPI.update(id, {
        status,
        priority,
        admin_notes: adminNotes,
      });
      setTicket(updated);
      addToast("Ticket updated successfully.", "success");
    } catch (err) {
      addToast(err.response?.data?.detail || "Failed to update ticket.", "error");
    } finally {
      setSaving(false);
    }
  };

  if (loading) return <div className="p-8 text-sm text-slate-500">Loading ticket details...</div>;
  if (!ticket) return <div className="p-8 text-sm text-rose-600">Support ticket not found.</div>;

  return (
    <div className="max-w-4xl space-y-6">
      <button
        onClick={() => navigate("/tickets")}
        className="inline-flex items-center gap-2 text-sm font-medium text-slate-600 hover:text-blue-600"
      >
        <ArrowLeft className="h-4 w-4" /> Back to Support Tickets
      </button>

      <div className="rounded-2xl bg-white p-6 border border-slate-200 shadow-sm space-y-5">
        <div className="flex flex-wrap items-start justify-between gap-4 border-b border-slate-100 pb-4">
          <div>
            <span className="text-xs font-bold uppercase tracking-wider text-blue-600">
              {ticket.ticket_code}
            </span>
            <h2 className="mt-1 text-xl font-bold text-slate-900">{ticket.subject}</h2>
            <p className="mt-1 text-xs text-slate-500">
              Created {new Date(ticket.created_at).toLocaleString()} · Language: {ticket.language} ·
              ML Confidence: {(ticket.confidence * 100).toFixed(1)}%
            </p>
          </div>
          <div className="flex items-center gap-2">
            <PriorityBadge priority={ticket.priority} />
            <SentimentBadge sentiment={ticket.sentiment} />
            <StatusBadge status={ticket.status} />
          </div>
        </div>

        <div>
          <h3 className="text-xs font-semibold uppercase text-slate-500 mb-1.5">Customer Description</h3>
          <p className="rounded-xl bg-slate-50 p-4 text-sm text-slate-800 whitespace-pre-wrap">
            {ticket.description}
          </p>
        </div>

        <form onSubmit={handleSave} className="space-y-4 border-t border-slate-100 pt-4">
          <h3 className="text-sm font-bold text-slate-900">Ticket Management</h3>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-medium text-slate-600 mb-1">Status</label>
              <select
                value={status}
                onChange={(e) => setStatus(e.target.value)}
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm bg-white"
              >
                {["Open", "In Progress", "Resolved", "Closed"].map((s) => (
                  <option key={s} value={s}>{s}</option>
                ))}
              </select>
            </div>
            <div>
              <label className="block text-xs font-medium text-slate-600 mb-1">Priority</label>
              <select
                value={priority}
                onChange={(e) => setPriority(e.target.value)}
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm bg-white"
              >
                {["Low", "Medium", "High", "Critical"].map((p) => (
                  <option key={p} value={p}>{p}</option>
                ))}
              </select>
            </div>
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">Resolution / Admin Notes</label>
            <textarea
              rows={3}
              value={adminNotes}
              onChange={(e) => setAdminNotes(e.target.value)}
              placeholder="Add diagnostic findings or resolution notes..."
              className="w-full rounded-xl border border-slate-200 px-3.5 py-2.5 text-sm focus:border-blue-500 focus:outline-none"
            />
          </div>

          <button
            type="submit"
            disabled={saving}
            className="inline-flex items-center gap-2 rounded-xl bg-blue-600 px-5 py-2.5 text-sm font-semibold text-white hover:bg-blue-700 disabled:opacity-60"
          >
            <Save className="h-4 w-4" />
            {saving ? "Saving..." : "Save Changes"}
          </button>
        </form>
      </div>
    </div>
  );
}
