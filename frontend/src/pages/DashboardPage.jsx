import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import {
  Ticket,
  Clock,
  CheckCircle2,
  AlertTriangle,
  MessageSquareText,
  ArrowRight,
  Cpu,
  ChevronRight,
  ChevronLeft,
  RefreshCw,
} from "lucide-react";
import { analyticsAPI } from "../services/api";
import { PriorityBadge, StatusBadge } from "../components/Badges";
import { useAuth } from "../context/AuthContext";
import { useLanguage } from "../context/LanguageContext";

export default function DashboardPage() {
  const { user } = useAuth();
  const { t } = useLanguage();
  const [summary, setSummary] = useState(null);
  const [health, setHealth] = useState(null);
  const [loading, setLoading] = useState(true);
  const [sideCardOpen, setSideCardOpen] = useState(true);

  const fetchDashboard = () => {
    setLoading(true);
    const reqs = user
      ? [analyticsAPI.summary(), analyticsAPI.health()]
      : [Promise.resolve(null), analyticsAPI.health()];
    Promise.all(reqs)
      .then(([s, h]) => {
        setSummary(s);
        setHealth(h);
      })
      .catch(() => {})
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    fetchDashboard();
  }, [user]);

  if (loading) {
    return (
      <div className="space-y-4">
        <div className="h-8 w-48 animate-pulse rounded-lg bg-slate-200" />
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {[1, 2, 3, 4].map((i) => (
            <div key={i} className="h-28 animate-pulse rounded-2xl bg-white border border-slate-200" />
          ))}
        </div>
      </div>
    );
  }

  const cards = [
    {
      label: t.dashboard.totalTickets,
      value: summary?.total_tickets ?? 0,
      icon: Ticket,
      color: "bg-blue-50 text-blue-600 ring-blue-100",
    },
    {
      label: t.dashboard.openTickets,
      value: summary?.open_tickets ?? 0,
      icon: Clock,
      color: "bg-amber-50 text-amber-600 ring-amber-100",
    },
    {
      label: t.dashboard.resolvedTickets,
      value: summary?.resolved_tickets ?? 0,
      icon: CheckCircle2,
      color: "bg-emerald-50 text-emerald-600 ring-emerald-100",
    },
    {
      label: t.dashboard.criticalTickets,
      value: summary?.critical_tickets ?? 0,
      icon: AlertTriangle,
      color: "bg-rose-50 text-rose-600 ring-rose-100",
    },
  ];

  return (
    <div className="space-y-6">
      {/* Executive Header Banner */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 rounded-2xl bg-gradient-to-r from-white via-white to-blue-50/70 p-6 border border-slate-200/90 shadow-xs">
        <div>
          <h2 className="text-2xl font-bold text-slate-900 tracking-tight">{t.dashboard.title}</h2>
          <p className="mt-1 text-sm text-slate-500">{t.dashboard.subtitle}</p>
        </div>
        <div className="flex items-center gap-2.5 shrink-0">
          <button
            onClick={fetchDashboard}
            className="inline-flex items-center justify-center rounded-xl border border-slate-200 bg-white p-2.5 text-slate-700 hover:bg-slate-50 transition-colors"
            title="Refresh"
            aria-label="Refresh dashboard"
          >
            <RefreshCw className="h-4 w-4" />
          </button>

          <button
            onClick={() => setSideCardOpen((prev) => !prev)}
            className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 bg-white px-3.5 py-2.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 transition-colors"
            title={sideCardOpen ? "Hide ML Status Card" : "Show ML Status Card"}
          >
            <Cpu className="h-4 w-4 text-blue-600" />
            {sideCardOpen ? <ChevronRight className="h-3.5 w-3.5" /> : <ChevronLeft className="h-3.5 w-3.5" />}
          </button>

          <Link
            to="/chat"
            className="inline-flex items-center gap-2 rounded-xl bg-blue-600 px-4 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-blue-700 transition-colors"
          >
            <MessageSquareText className="h-4 w-4" />
            {t.dashboard.startChat}
          </Link>
        </div>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {cards.map(({ label, value, icon: Icon, color }) => (
          <div
            key={label}
            className="rounded-2xl bg-white p-5 border border-slate-200/90 shadow-xs hover:shadow-md hover:border-blue-200 transition-all"
          >
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-slate-500">{label}</span>
              <div className={`rounded-xl p-2.5 ring-1 ${color}`}>
                <Icon className="h-5 w-5" />
              </div>
            </div>
            <p className="mt-3 text-3xl font-bold text-slate-900 tracking-tight">{value}</p>
          </div>
        ))}
      </div>

      {/* Main Grid with Collapsible Side Card */}
      <div className={`grid grid-cols-1 ${sideCardOpen ? "lg:grid-cols-3" : "lg:grid-cols-1"} gap-6`}>
        <div
          className={`${
            sideCardOpen ? "lg:col-span-2" : ""
          } rounded-2xl bg-white border border-slate-200/90 shadow-xs overflow-hidden`}
        >
          <div className="flex items-center justify-between px-6 py-4 border-b border-slate-100 bg-slate-50/40">
            <h3 className="text-base font-semibold text-slate-900">{t.dashboard.recentTickets}</h3>
            <Link
              to="/tickets"
              className="text-xs font-semibold text-blue-600 hover:underline flex items-center gap-1"
            >
              {t.dashboard.viewAll} <ArrowRight className="h-3.5 w-3.5" />
            </Link>
          </div>
          {summary?.recent_tickets?.length ? (
            <div className="divide-y divide-slate-100">
              {summary.recent_tickets.slice(0, 5).map((ticket) => (
                <Link
                  key={ticket.id}
                  to={`/tickets/${ticket.id}`}
                  className="flex items-center justify-between px-6 py-3.5 hover:bg-blue-50/30 transition-colors"
                >
                  <div className="min-w-0 pr-4">
                    <p className="text-sm font-semibold text-slate-900 truncate">{ticket.subject}</p>
                    <p className="text-xs text-slate-500">
                      {ticket.ticket_code} · {ticket.category} · {ticket.language}
                    </p>
                  </div>
                  <div className="flex items-center gap-2 shrink-0">
                    <PriorityBadge priority={ticket.priority} />
                    <StatusBadge status={ticket.status} />
                  </div>
                </Link>
              ))}
            </div>
          ) : (
            <div className="p-10 text-center text-sm text-slate-500">{t.dashboard.noTickets}</div>
          )}
        </div>

        {sideCardOpen && (
          <div className="rounded-2xl bg-white border border-slate-200/90 shadow-xs p-6 space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2.5">
                <div className="rounded-xl bg-blue-50 p-2 text-blue-600 ring-1 ring-blue-100">
                  <Cpu className="h-5 w-5" />
                </div>
                <div>
                  <h3 className="text-base font-semibold text-slate-900">{t.dashboard.mlStatus}</h3>
                  <p className="text-xs text-slate-500">{t.dashboard.zeroLlm}</p>
                </div>
              </div>
              <button
                onClick={() => setSideCardOpen(false)}
                className="rounded-lg p-1.5 text-slate-400 hover:bg-slate-100 hover:text-slate-600"
                title="Close side card"
              >
                <ChevronRight className="h-4 w-4" />
              </button>
            </div>

            <div className="space-y-2.5 text-sm">
              <div className="flex justify-between py-2 border-b border-slate-100">
                <span className="text-slate-500">{t.dashboard.backendModels}</span>
                <span className="font-semibold text-emerald-600">
                  {health?.models_loaded ? t.dashboard.loadedReady : t.dashboard.unavailable}
                </span>
              </div>
              <div className="flex justify-between py-2 border-b border-slate-100">
                <span className="text-slate-500">{t.dashboard.supportedLangs}</span>
                <span className="font-semibold text-slate-900">
                  {health?.supported_languages?.length ?? 12}
                </span>
              </div>
              <div className="flex justify-between py-2 border-b border-slate-100">
                <span className="text-slate-500">{t.dashboard.categoryModel}</span>
                <span className="font-semibold text-slate-900">
                  {summary?.model_metadata?.targets?.category?.best_model || "Random Forest"}
                </span>
              </div>
              <div className="flex justify-between py-2">
                <span className="text-slate-500">{t.dashboard.testAccuracy}</span>
                <span className="font-semibold text-blue-600">
                  {summary?.model_metadata?.targets?.category?.test_metrics?.accuracy
                    ? `${(summary.model_metadata.targets.category.test_metrics.accuracy * 100).toFixed(1)}%`
                    : "—"}
                </span>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
