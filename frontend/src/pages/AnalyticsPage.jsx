import { useEffect, useState } from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  CartesianGrid,
  Legend,
} from "recharts";
import { RefreshCw } from "lucide-react";
import { analyticsAPI } from "../services/api";
import { useLanguage } from "../context/LanguageContext";

const COLORS = ["#2563eb", "#0ea5e9", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6"];

function EmptyChart({ message }) {
  return (
    <div className="flex h-64 items-center justify-center rounded-xl border border-dashed border-slate-200 bg-slate-50/60 p-6 text-center text-xs text-slate-500">
      {message}
    </div>
  );
}

export default function AnalyticsPage() {
  const { t } = useLanguage();
  const [summary, setSummary] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchAnalytics = () => {
    setLoading(true);
    analyticsAPI
      .summary()
      .then(setSummary)
      .catch((err) => setError(err.response?.data?.detail || "Could not load analytics from backend."))
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    fetchAnalytics();
  }, []);

  if (loading) return <div className="p-8 text-sm text-slate-500">Loading analytics...</div>;
  if (error) return <div className="p-8 text-sm text-rose-600">{error}</div>;

  const targets = summary?.model_metadata?.targets || {};
  const byCategory = summary?.by_category || [];
  const byPriority = summary?.by_priority || [];
  const byLanguage = summary?.by_language || [];
  const bySentiment = summary?.by_sentiment || [];

  const categoryComparisonData = Object.entries(targets?.category?.validation_comparison || {}).map(
    ([algorithm, metrics]) => ({
      algorithm: algorithm.replace("Multinomial ", "").replace("Support Vector Machine", "SVM"),
      Accuracy: Number((metrics.accuracy * 100).toFixed(1)),
      F1: Number((metrics.f1_weighted * 100).toFixed(1)),
    })
  );

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between gap-4">
        <div>
          <h2 className="text-2xl font-bold text-slate-900">{t.analytics.title}</h2>
          <p className="text-sm text-slate-500">{t.analytics.subtitle}</p>
        </div>
        <button
          onClick={fetchAnalytics}
          className="inline-flex items-center justify-center rounded-xl border border-slate-200 bg-white p-2.5 text-slate-700 hover:bg-slate-50"
          title="Refresh"
          aria-label="Refresh analytics"
        >
          <RefreshCw className="h-4 w-4" />
        </button>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="rounded-2xl bg-white p-6 border border-slate-200 shadow-sm">
          <h3 className="text-base font-semibold text-slate-900 mb-4">{t.analytics.byCategory}</h3>
          {byCategory.length === 0 ? (
            <EmptyChart message="No tickets in database yet. Create a ticket from AI Support Chat or Support Tickets to view category distribution." />
          ) : (
            <div className="h-64 min-h-[256px] w-full">
              <ResponsiveContainer width="100%" height={256}>
                <BarChart data={byCategory}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                  <XAxis dataKey="name" tick={{ fontSize: 11 }} />
                  <YAxis allowDecimals={false} />
                  <Tooltip />
                  <Bar dataKey="value" fill="#2563eb" radius={[6, 6, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          )}
        </div>

        <div className="rounded-2xl bg-white p-6 border border-slate-200 shadow-sm">
          <h3 className="text-base font-semibold text-slate-900 mb-4">{t.analytics.byPriority}</h3>
          {byPriority.length === 0 ? (
            <EmptyChart message="No tickets in database yet. Priority chart will appear once tickets are created." />
          ) : (
            <div className="h-64 min-h-[256px] w-full">
              <ResponsiveContainer width="100%" height={256}>
                <PieChart>
                  <Pie data={byPriority} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={85} label>
                    {byPriority.map((_, idx) => (
                      <Cell key={idx} fill={COLORS[idx % COLORS.length]} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            </div>
          )}
        </div>

        <div className="rounded-2xl bg-white p-6 border border-slate-200 shadow-sm">
          <h3 className="text-base font-semibold text-slate-900 mb-4">{t.analytics.byLanguage}</h3>
          {byLanguage.length === 0 ? (
            <EmptyChart message="No tickets in database yet. Language chart will appear once tickets are created." />
          ) : (
            <div className="h-64 min-h-[256px] w-full">
              <ResponsiveContainer width="100%" height={256}>
                <BarChart data={byLanguage}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                  <XAxis dataKey="name" tick={{ fontSize: 11 }} />
                  <YAxis allowDecimals={false} />
                  <Tooltip />
                  <Bar dataKey="value" fill="#0ea5e9" radius={[6, 6, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          )}
        </div>

        <div className="rounded-2xl bg-white p-6 border border-slate-200 shadow-sm">
          <h3 className="text-base font-semibold text-slate-900 mb-4">{t.analytics.bySentiment}</h3>
          {bySentiment.length === 0 ? (
            <EmptyChart message="No tickets in database yet. Sentiment chart will appear once tickets are created." />
          ) : (
            <div className="h-64 min-h-[256px] w-full">
              <ResponsiveContainer width="100%" height={256}>
                <PieChart>
                  <Pie data={bySentiment} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={85} label>
                    {bySentiment.map((_, idx) => (
                      <Cell key={idx} fill={COLORS[(idx + 2) % COLORS.length]} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            </div>
          )}
        </div>
      </div>

      {/* ML Algorithm Comparison Chart */}
      <div className="rounded-2xl bg-white p-6 border border-slate-200 shadow-sm space-y-6">
        <div>
          <h3 className="text-base font-semibold text-slate-900">{t.analytics.modelPerf}</h3>
          <p className="text-xs text-slate-500 mt-0.5">
            Validation accuracy & weighted F1-score (%) across all 4 trained Scikit-learn algorithms
          </p>
        </div>

        {categoryComparisonData.length > 0 && (
          <div className="h-64 min-h-[256px] w-full">
            <ResponsiveContainer width="100%" height={256}>
              <BarChart data={categoryComparisonData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="algorithm" tick={{ fontSize: 12 }} />
                <YAxis domain={[0, 100]} unit="%" />
                <Tooltip />
                <Legend />
                <Bar dataKey="Accuracy" fill="#2563eb" radius={[6, 6, 0, 0]} />
                <Bar dataKey="F1" fill="#10b981" radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        )}

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {Object.entries(targets).map(([target, info]) => (
            <div key={target} className="rounded-xl bg-slate-50 p-4 border border-slate-200">
              <p className="text-xs font-bold uppercase text-blue-600">{target}</p>
              <p className="mt-1 text-sm font-semibold text-slate-900">{info.best_model}</p>
              <div className="mt-3 space-y-1 text-xs text-slate-600">
                <div className="flex justify-between">
                  <span>Accuracy</span>
                  <strong className="text-slate-900">{(info.test_metrics.accuracy * 100).toFixed(2)}%</strong>
                </div>
                <div className="flex justify-between">
                  <span>F1 (Weighted)</span>
                  <strong className="text-slate-900">{(info.test_metrics.f1_weighted * 100).toFixed(2)}%</strong>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
