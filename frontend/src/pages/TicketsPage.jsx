import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Search, Plus, Ticket as TicketIcon, ChevronLeft, ChevronRight, RefreshCw } from "lucide-react";
import { EV_CATEGORIES, SUPPORTED_LANGUAGES, ticketsAPI } from "../services/api";
import { PriorityBadge, SentimentBadge, StatusBadge } from "../components/Badges";
import { useLanguage } from "../context/LanguageContext";
import { useToast } from "../context/ToastContext";

export default function TicketsPage() {
  const { t } = useLanguage();
  const [data, setData] = useState({ total: 0, page: 1, page_size: 10, items: [] });
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("");
  const [priority, setPriority] = useState("");
  const [status, setStatus] = useState("");
  const [language, setLanguage] = useState("");
  const [page, setPage] = useState(1);
  const [loading, setLoading] = useState(true);

  const [showModal, setShowModal] = useState(false);
  const [newSubject, setNewSubject] = useState("");
  const [newDesc, setNewDesc] = useState("");
  const [newCategory, setNewCategory] = useState("");
  const [mlPreview, setMlPreview] = useState(null);
  const [predicting, setPredicting] = useState(false);
  const [creating, setCreating] = useState(false);
  const { addToast } = useToast();

  const fetchTickets = () => {
    setLoading(true);
    ticketsAPI
      .list({
        search: search || undefined,
        category: category || undefined,
        priority: priority || undefined,
        status: status || undefined,
        language: language || undefined,
        page,
        page_size: 10,
      })
      .then(setData)
      .catch(() => addToast("Failed to load support tickets.", "error"))
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    fetchTickets();
  }, [category, priority, status, language, page]);

  const handleSearchSubmit = (e) => {
    e.preventDefault();
    setPage(1);
    fetchTickets();
  };

  const handlePredictPreview = async () => {
    if (!newSubject.trim() || !newDesc.trim() || predicting) return;
    setPredicting(true);
    try {
      const pred = await ticketsAPI.predict({
        subject: newSubject.trim(),
        description: newDesc.trim(),
      });
      setMlPreview(pred);
      setNewCategory(pred.predicted_category);
    } catch (err) {
      addToast(err.response?.data?.detail || "Could not analyze ticket text.", "error");
    } finally {
      setPredicting(false);
    }
  };

  const handleCreate = async (e) => {
    e.preventDefault();
    if (!newSubject.trim() || !newDesc.trim()) return;
    setCreating(true);
    try {
      const created = await ticketsAPI.create({
        subject: newSubject.trim(),
        description: newDesc.trim(),
        category: newCategory || undefined,
        priority: mlPreview?.predicted_priority || undefined,
        sentiment: mlPreview?.predicted_sentiment || undefined,
        language: mlPreview?.detected_language || undefined,
        confidence: mlPreview?.confidence?.overall ?? undefined,
      });
      addToast(`Ticket ${created.ticket_code} created (${created.category})`, "success");
      setShowModal(false);
      setNewSubject("");
      setNewDesc("");
      setNewCategory("");
      setMlPreview(null);
      fetchTickets();
    } catch (err) {
      addToast(err.response?.data?.detail || "Failed to create ticket.", "error");
    } finally {
      setCreating(false);
    }
  };

  const totalPages = Math.max(1, Math.ceil(data.total / data.page_size));

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h2 className="text-2xl font-bold text-slate-900">{t.tickets.title}</h2>
          <p className="text-sm text-slate-500">{t.tickets.subtitle}</p>
        </div>
        <div className="flex items-center gap-2">
          <button
            onClick={fetchTickets}
            disabled={loading}
            className="inline-flex items-center justify-center rounded-xl border border-slate-200 bg-white p-2.5 text-slate-700 hover:bg-slate-50 disabled:opacity-60"
            title="Refresh"
            aria-label="Refresh tickets"
          >
            <RefreshCw className={`h-4 w-4 ${loading ? "animate-spin" : ""}`} />
          </button>
          <button
            onClick={() => setShowModal(true)}
            className="inline-flex items-center gap-2 rounded-xl bg-blue-600 px-4 py-2.5 text-sm font-semibold text-white hover:bg-blue-700"
          >
            <Plus className="h-4 w-4" /> {t.tickets.newTicket}
          </button>
        </div>
      </div>

      {/* Filters */}
      <div className="rounded-2xl bg-white p-4 border border-slate-200 shadow-sm space-y-3">
        <form onSubmit={handleSearchSubmit} className="flex flex-col sm:flex-row gap-3">
          <div className="relative flex-1">
            <Search className="absolute left-3.5 top-3 h-4 w-4 text-slate-400" />
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Search by ticket code, subject, or description..."
              className="w-full rounded-xl border border-slate-200 pl-10 pr-4 py-2 text-sm focus:border-blue-500 focus:outline-none"
            />
          </div>
          <button
            type="submit"
            className="rounded-xl bg-slate-900 px-4 py-2 text-sm font-semibold text-white hover:bg-slate-800"
          >
            Search
          </button>
        </form>

        <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
          <select
            value={category}
            onChange={(e) => { setCategory(e.target.value); setPage(1); }}
            className="rounded-xl border border-slate-200 px-3 py-2 text-xs font-medium bg-white"
          >
            <option value="">All Categories</option>
            {EV_CATEGORIES.map((c) => <option key={c} value={c}>{c}</option>)}
          </select>

          <select
            value={priority}
            onChange={(e) => { setPriority(e.target.value); setPage(1); }}
            className="rounded-xl border border-slate-200 px-3 py-2 text-xs font-medium bg-white"
          >
            <option value="">All Priorities</option>
            {["Low", "Medium", "High", "Critical"].map((p) => <option key={p} value={p}>{p}</option>)}
          </select>

          <select
            value={status}
            onChange={(e) => { setStatus(e.target.value); setPage(1); }}
            className="rounded-xl border border-slate-200 px-3 py-2 text-xs font-medium bg-white"
          >
            <option value="">All Statuses</option>
            {["Open", "In Progress", "Resolved", "Closed"].map((s) => <option key={s} value={s}>{s}</option>)}
          </select>

          <select
            value={language}
            onChange={(e) => { setLanguage(e.target.value); setPage(1); }}
            className="rounded-xl border border-slate-200 px-3 py-2 text-xs font-medium bg-white"
          >
            <option value="">All Languages</option>
            {SUPPORTED_LANGUAGES.map((l) => <option key={l} value={l}>{l}</option>)}
          </select>
        </div>
      </div>

      {/* Table */}
      <div className="rounded-2xl bg-white border border-slate-200 shadow-sm overflow-hidden">
        {loading ? (
          <div className="p-8 text-center text-sm text-slate-500">Loading tickets...</div>
        ) : data.items.length === 0 ? (
          <div className="p-12 text-center">
            <TicketIcon className="mx-auto h-10 w-10 text-slate-300" />
            <h3 className="mt-3 text-base font-semibold text-slate-900">No tickets found</h3>
            <p className="mt-1 text-sm text-slate-500">Try adjusting your filters or create a new ticket.</p>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead className="bg-slate-50 text-xs font-semibold text-slate-500 uppercase border-b border-slate-200">
                <tr>
                  <th className="px-5 py-3.5">Ticket</th>
                  <th className="px-5 py-3.5">Category</th>
                  <th className="px-5 py-3.5">Priority</th>
                  <th className="px-5 py-3.5">Sentiment</th>
                  <th className="px-5 py-3.5">Language</th>
                  <th className="px-5 py-3.5">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {data.items.map((t) => (
                  <tr key={t.id} className="hover:bg-slate-50 transition-colors">
                    <td className="px-5 py-3.5">
                      <Link to={`/tickets/${t.id}`} className="font-semibold text-blue-600 hover:underline">
                        {t.ticket_code}
                      </Link>
                      <p className="text-xs text-slate-600 truncate max-w-xs">{t.subject}</p>
                    </td>
                    <td className="px-5 py-3.5 text-xs font-medium text-slate-700">{t.category}</td>
                    <td className="px-5 py-3.5"><PriorityBadge priority={t.priority} /></td>
                    <td className="px-5 py-3.5"><SentimentBadge sentiment={t.sentiment} /></td>
                    <td className="px-5 py-3.5 text-xs text-slate-600">{t.language}</td>
                    <td className="px-5 py-3.5"><StatusBadge status={t.status} /></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {/* Pagination */}
        <div className="flex items-center justify-between border-t border-slate-100 px-5 py-3 text-xs text-slate-500">
          <span>Showing {data.items.length} of {data.total} tickets</span>
          <div className="flex items-center gap-2">
            <button
              disabled={page <= 1}
              onClick={() => setPage((p) => p - 1)}
              className="rounded-lg border border-slate-200 p-1.5 disabled:opacity-40"
            >
              <ChevronLeft className="h-4 w-4" />
            </button>
            <span>Page {page} of {totalPages}</span>
            <button
              disabled={page >= totalPages}
              onClick={() => setPage((p) => p + 1)}
              className="rounded-lg border border-slate-200 p-1.5 disabled:opacity-40"
            >
              <ChevronRight className="h-4 w-4" />
            </button>
          </div>
        </div>
      </div>

      {/* Create Ticket Modal */}
      {showModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/40 p-4">
          <div className="w-full max-w-lg rounded-2xl bg-white p-6 shadow-xl border border-slate-200">
            <h3 className="text-lg font-bold text-slate-900 mb-1">Create Support Ticket</h3>
            <p className="text-xs text-slate-500 mb-4">
              Enter your subject and description, preview the custom ML prediction, and confirm or correct the category before submitting.
            </p>
            <form onSubmit={handleCreate} className="space-y-4">
              <div>
                <div className="flex justify-between mb-1">
                  <label className="block text-sm font-medium text-slate-700">Subject</label>
                  <span className="text-[11px] text-slate-400">{newSubject.length}/100</span>
                </div>
                <input
                  type="text"
                  maxLength={100}
                  value={newSubject}
                  onChange={(e) => setNewSubject(e.target.value)}
                  placeholder="Brief summary of the EV issue"
                  className="w-full rounded-xl border border-slate-200 px-3.5 py-2.5 text-sm focus:border-blue-500 focus:outline-none"
                  required
                />
              </div>

              <div>
                <div className="flex justify-between mb-1">
                  <label className="block text-sm font-medium text-slate-700">Description</label>
                  <span className="text-[11px] text-slate-400">{newDesc.length}/1000</span>
                </div>
                <textarea
                  rows={4}
                  maxLength={1000}
                  value={newDesc}
                  onChange={(e) => setNewDesc(e.target.value)}
                  placeholder="Describe your EV issue in detail..."
                  className="w-full rounded-xl border border-slate-200 px-3.5 py-2.5 text-sm focus:border-blue-500 focus:outline-none"
                  required
                />
              </div>

              <div className="flex items-center justify-between gap-2">
                <button
                  type="button"
                  onClick={handlePredictPreview}
                  disabled={predicting || !newSubject.trim() || !newDesc.trim()}
                  className="rounded-xl border border-blue-200 bg-blue-50 px-3.5 py-1.5 text-xs font-semibold text-blue-700 hover:bg-blue-100 disabled:opacity-50"
                >
                  {predicting ? "Predicting..." : "Analyze with AI"}
                </button>
                {mlPreview && (
                  <div className="flex flex-wrap items-center gap-1.5 text-[11px]">
                    <PriorityBadge priority={mlPreview.predicted_priority} />
                    <SentimentBadge sentiment={mlPreview.predicted_sentiment} />
                    <span className="text-slate-600 font-medium">
                      Confidence: {(mlPreview.confidence.overall * 100).toFixed(1)}%
                    </span>
                  </div>
                )}
              </div>

              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">
                  Category {mlPreview ? "(AI Suggested — You May Correct)" : ""}
                </label>
                <select
                  value={newCategory}
                  onChange={(e) => setNewCategory(e.target.value)}
                  className="w-full rounded-xl border border-slate-200 px-3.5 py-2.5 text-sm bg-white focus:border-blue-500 focus:outline-none"
                  required
                >
                  <option value="">Select a category...</option>
                  {EV_CATEGORIES.map((c) => (
                    <option key={c} value={c}>{c}</option>
                  ))}
                </select>
              </div>

              <div className="flex justify-end gap-2">
                <button
                  type="button"
                  onClick={() => setShowModal(false)}
                  className="rounded-xl border border-slate-200 px-4 py-2 text-sm font-medium text-slate-600 hover:bg-slate-50"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={creating || !newCategory}
                  className="rounded-xl bg-blue-600 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-700 disabled:opacity-60"
                >
                  {creating ? "Submitting..." : "Submit Ticket"}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
