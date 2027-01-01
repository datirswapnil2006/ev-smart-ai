import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import {
  ShieldAlert,
  Ticket,
  Clock,
  CheckCircle2,
  AlertTriangle,
  Search,
} from "lucide-react";
import {
  AreaChart,
  Area,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid,
} from "recharts";
import { analyticsAPI, ticketsAPI } from "../services/api";
import { useAuth } from "../context/AuthContext";
import { useToast } from "../context/ToastContext";
import { PriorityBadge } from "../components/Badges";

export default function AdminDashboardPage() {
  const { user } = useAuth();
  const { addToast } = useToast();

  const [summary, setSummary] = useState(null);
  const [tickets, setTickets] = useState([]);
  const [search, setSearch] = useState("");
  const [statusFilter, setStatusFilter] = useState("");
  const [loading, setLoading] = useState(true);

  const loadAdminData = () => {
    setLoading(true);
    Promise.all([
      analyticsAPI.adminSummary(),
      ticketsAPI.list({ search: search || undefined, status: statusFilter || undefined, page_size: 20 }),
    ])
      .then(([s, t]) => {
        setSummary(s);
        setTickets(t.items || []);
      })
      .catch((err) => {
        addToast(err.response?.data?.detail || "Admin access required.", "error");
      })
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    if (user?.role === "admin") {
      loadAdminData();
    } else {
      setLoading(false);
    }
  }, [user, statusFilter]);

  const handleStatusChange = async (ticketId, newStatus) => {
    try {
      const updated = await ticketsAPI.adminUpdate(ticketId, { status: newStatus });
      setTickets((prev) => prev.map((t) => (t.id === ticketId ? updated : t)));
      addToast(`Ticket ${updated.ticket_code} marked ${newStatus}.`, "success");
      analyticsAPI.adminSummary().then(setSummary).catch(() => {});
    } catch (err) {
      addToast(err.response?.data?.detail || "Failed to update ticket.", "error");
    }
  };

  if (!user || user.role !== "admin") {
    return (
      <div className="max-w-xl mx-auto rounded-2xl bg-white p-8 border border-slate-200 text-center space-y-4">
        <ShieldAlert className="mx-auto h-12 w-12 text-rose-500" />
        <h2 className="text-xl font-bold text-slate-900">Administrator Access Required</h2>
        <p className="text-sm text-slate-500">
          Only authorized administrators can access the Admin Console, ticket management, and system analytics.
        </p>
        <Link
          to="/login"
          className="inline-block rounded-xl bg-blue-600 px-5 py-2.5 text-sm font-semibold text-white hover:bg-blue-700"
        >
          Sign in as Administrator
        </Link>
      </div>
    );
  }

  if (loading) return <div className="p-8 text-sm text-slate-500">Loading Admin Dashboard...</div>;

  const kpis = [
    { label: "Total Tickets", value: summary?.total_tickets ?? 0, icon: Ticket, color: "bg-blue-50 text-blue-600" },
    { label: "Open Tickets", value: summary?.open_tickets ?? 0, icon: Clock, color: "bg-amber-50 text-amber-600" },
    { label: "Resolved Tickets", value: summary?.resolved_tickets ?? 0, icon: CheckCircle2, color: "bg-emerald-50 text-emerald-600" },
    { label: "Critical Tickets", value: summary?.critical_tickets ?? 0, icon: AlertTriangle, color: "bg-rose-50 text-rose-600" },
  ];

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-slate-900">Admin Dashboard & Ticket Management</h2>
        <p className="text-sm text-slate-500">
          Monitor EV support operations, ticket trends, and custom ML model performance.
        </p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {kpis.map(({ label, value, icon: Icon, color }) => (
          <div key={label} className="rounded-2xl bg-white p-5 border border-slate-200 shadow-sm">
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-slate-500">{label}</span>
              <div className={`rounded-xl p-2 ${color}`}>
                <Icon className="h-5 w-5" />
              </div>
            </div>
            <p className="mt-3 text-3xl font-bold text-slate-900">{value}</p>
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="rounded-2xl bg-white p-6 border border-slate-200 shadow-sm">
          <h3 className="text-base font-semibold text-slate-900 mb-4">Ticket Volume Trends</h3>
          <div className="h-60">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={summary?.ticket_trends || []}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="date" tick={{ fontSize: 11 }} />
                <YAxis allowDecimals={false} />
                <Tooltip />
                <Area type="monotone" dataKey="tickets" stroke="#2563eb" fill="#dbeafe" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="rounded-2xl bg-white p-6 border border-slate-200 shadow-sm">
          <h3 className="text-base font-semibold text-slate-900 mb-4">Tickets by Category</h3>
          <div className="h-60">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={summary?.by_category || []}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="name" tick={{ fontSize: 11 }} />
                <YAxis allowDecimals={false} />
                <Tooltip />
                <Bar dataKey="value" fill="#2563eb" radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* Admin Ticket Management Table */}
      <div className="rounded-2xl bg-white border border-slate-200 shadow-sm overflow-hidden">
        <div className="flex flex-wrap items-center justify-between gap-3 px-6 py-4 border-b border-slate-100">
          <h3 className="text-base font-semibold text-slate-900">Manage Support Tickets</h3>
          <div className="flex items-center gap-2">
            <div className="relative">
              <Search className="absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                onKeyDown={(e) => e.key === "Enter" && loadAdminData()}
                placeholder="Search tickets..."
                className="rounded-xl border border-slate-200 pl-9 pr-3 py-1.5 text-xs"
              />
            </div>
            <select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
              className="rounded-xl border border-slate-200 px-3 py-1.5 text-xs bg-white"
            >
              <option value="">All Statuses</option>
              {["Open", "In Progress", "Resolved", "Closed"].map((s) => (
                <option key={s} value={s}>{s}</option>
              ))}
            </select>
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-50 text-xs font-semibold text-slate-500 uppercase border-b border-slate-200">
              <tr>
                <th className="px-5 py-3">Ticket</th>
                <th className="px-5 py-3">Category</th>
                <th className="px-5 py-3">Priority</th>
                <th className="px-5 py-3">Language</th>
                <th className="px-5 py-3">Update Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {tickets.map((t) => (
                <tr key={t.id} className="hover:bg-slate-50">
                  <td className="px-5 py-3">
                    <Link to={`/tickets/${t.id}`} className="font-semibold text-blue-600 hover:underline">
                      {t.ticket_code}
                    </Link>
                    <p className="text-xs text-slate-500 truncate max-w-xs">{t.subject}</p>
                  </td>
                  <td className="px-5 py-3 text-xs text-slate-700">{t.category}</td>
                  <td className="px-5 py-3"><PriorityBadge priority={t.priority} /></td>
                  <td className="px-5 py-3 text-xs text-slate-600">{t.language}</td>
                  <td className="px-5 py-3">
                    <select
                      value={t.status}
                      onChange={(e) => handleStatusChange(t.id, e.target.value)}
                      className="rounded-lg border border-slate-200 px-2.5 py-1 text-xs font-medium bg-white"
                    >
                      {["Open", "In Progress", "Resolved", "Closed"].map((s) => (
                        <option key={s} value={s}>{s}</option>
                      ))}
                    </select>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
