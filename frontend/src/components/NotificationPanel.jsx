import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { Bell, AlertTriangle, CheckCircle2, ArrowRight } from "lucide-react";
import { analyticsAPI } from "../services/api";
import { useLanguage } from "../context/LanguageContext";

export default function NotificationPanel() {
  const { t } = useLanguage();
  const [open, setOpen] = useState(false);
  const [recent, setRecent] = useState([]);
  const panelRef = useRef(null);

  useEffect(() => {
    if (open) {
      analyticsAPI
        .summary()
        .then((s) => setRecent(s.recent_tickets || []))
        .catch(() => {});
    }
  }, [open]);

  useEffect(() => {
    const handleClickOutside = (e) => {
      if (panelRef.current && !panelRef.current.contains(e.target)) {
        setOpen(false);
      }
    };
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  return (
    <div className="relative" ref={panelRef}>
      <button
        type="button"
        onClick={() => setOpen((o) => !o)}
        className="relative rounded-lg border border-slate-200 bg-white p-2 text-slate-600 hover:bg-slate-50 hover:text-blue-600 focus:outline-none focus:ring-2 focus:ring-blue-100 transition-colors"
        title={t.nav.notifications}
        aria-label={t.nav.notifications}
      >
        <Bell className="h-4 w-4" />
        {recent.some((r) => r.priority === "Critical" && r.status === "Open") && (
          <span className="absolute right-1.5 top-1.5 h-2 w-2 rounded-full bg-rose-500" />
        )}
      </button>

      {open && (
        <div className="absolute right-0 mt-2 w-80 rounded-xl border border-slate-200 bg-white shadow-lg z-40 overflow-hidden">
          <div className="flex items-center justify-between px-4 py-3 border-b border-slate-100 bg-slate-50/70">
            <span className="text-xs font-bold uppercase tracking-wider text-slate-700">
              {t.nav.notifications}
            </span>
            <Link
              to="/notifications"
              onClick={() => setOpen(false)}
              className="inline-flex items-center gap-1 text-xs font-semibold text-blue-600 hover:underline"
            >
              View all <ArrowRight className="h-3 w-3" />
            </Link>
          </div>

          {recent.length === 0 ? (
            <div className="p-6 text-center text-xs text-slate-500">
              {t.notifications.emptySubtitle}
            </div>
          ) : (
            <div className="max-h-72 overflow-y-auto divide-y divide-slate-100">
              {recent.slice(0, 5).map((item) => (
                <Link
                  key={item.id}
                  to={`/tickets/${item.id}`}
                  onClick={() => setOpen(false)}
                  className="flex items-start gap-3 px-4 py-3 hover:bg-slate-50 transition-colors"
                >
                  <div
                    className={`mt-0.5 rounded-lg p-1.5 ${
                      item.priority === "Critical" || item.priority === "High"
                        ? "bg-rose-50 text-rose-600"
                        : "bg-blue-50 text-blue-600"
                    }`}
                  >
                    {item.status === "Resolved" ? (
                      <CheckCircle2 className="h-3.5 w-3.5" />
                    ) : (
                      <AlertTriangle className="h-3.5 w-3.5" />
                    )}
                  </div>
                  <div className="min-w-0 flex-1">
                    <p className="text-xs font-semibold text-slate-900 truncate">
                      [{item.ticket_code}] {item.subject}
                    </p>
                    <p className="text-[11px] text-slate-500 mt-0.5">
                      {item.category} · {item.priority}
                    </p>
                  </div>
                </Link>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
