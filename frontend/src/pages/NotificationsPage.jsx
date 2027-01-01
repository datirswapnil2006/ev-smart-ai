import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Bell, AlertTriangle, CheckCircle2 } from "lucide-react";
import { analyticsAPI } from "../services/api";

export default function NotificationsPage() {
  const [recent, setRecent] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    analyticsAPI
      .summary()
      .then((s) => setRecent(s.recent_tickets || []))
      .catch(() => {})
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="max-w-3xl space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-slate-900">Notifications</h2>
        <p className="text-sm text-slate-500">Alerts for critical EV tickets and status updates.</p>
      </div>

      {loading ? (
        <div className="p-8 text-sm text-slate-500">Loading notifications...</div>
      ) : recent.length === 0 ? (
        <div className="rounded-2xl bg-white p-12 border border-slate-200 text-center">
          <Bell className="mx-auto h-10 w-10 text-slate-300" />
          <h3 className="mt-3 text-base font-semibold text-slate-900">All caught up</h3>
          <p className="mt-1 text-sm text-slate-500">No ticket notifications yet.</p>
        </div>
      ) : (
        <div className="space-y-3">
          {recent.map((t) => (
            <Link
              key={t.id}
              to={`/tickets/${t.id}`}
              className="flex items-start gap-4 rounded-2xl bg-white p-4 border border-slate-200 shadow-sm hover:border-blue-300"
            >
              <div
                className={`rounded-xl p-2 ${
                  t.priority === "Critical" || t.priority === "High"
                    ? "bg-rose-50 text-rose-600"
                    : "bg-blue-50 text-blue-600"
                }`}
              >
                {t.status === "Resolved" ? <CheckCircle2 className="h-5 w-5" /> : <AlertTriangle className="h-5 w-5" />}
              </div>
              <div className="flex-1 min-w-0">
                <p className="text-sm font-semibold text-slate-900">
                  [{t.ticket_code}] {t.subject}
                </p>
                <p className="text-xs text-slate-500 mt-0.5">
                  Category: {t.category} · Priority: {t.priority} · Status: {t.status}
                </p>
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
