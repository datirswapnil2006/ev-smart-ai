import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { MessageSquareText, Trash2, Clock, ArrowRight, RefreshCw } from "lucide-react";
import { chatAPI } from "../services/api";
import { useLanguage } from "../context/LanguageContext";
import { useToast } from "../context/ToastContext";

export default function ConversationsPage() {
  const { t } = useLanguage();
  const [conversations, setConversations] = useState([]);
  const [loading, setLoading] = useState(true);
  const { addToast } = useToast();
  const navigate = useNavigate();

  const loadConversations = () => {
    setLoading(true);
    chatAPI
      .listConversations()
      .then(setConversations)
      .catch(() => addToast("Failed to load conversation history.", "error"))
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    loadConversations();
  }, []);

  const handleDelete = async (id, e) => {
    e.stopPropagation();
    try {
      await chatAPI.deleteConversation(id);
      setConversations((prev) => prev.filter((c) => c.id !== id));
      addToast("Conversation deleted.", "info");
    } catch {
      addToast("Could not delete conversation.", "error");
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-2xl font-bold text-slate-900">{t.conversations.title}</h2>
          <p className="text-sm text-slate-500">{t.conversations.subtitle}</p>
        </div>
        <div className="flex items-center gap-2">
          <button
            onClick={loadConversations}
            disabled={loading}
            className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 bg-white px-3.5 py-2 text-sm font-medium text-slate-700 hover:bg-slate-50 disabled:opacity-60"
            title="Refresh"
          >
            <RefreshCw className={`h-4 w-4 ${loading ? "animate-spin" : ""}`} />
          </button>
          <button
            onClick={() => navigate("/chat")}
            className="rounded-xl bg-blue-600 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-700"
          >
            {t.conversations.newConv}
          </button>
        </div>
      </div>

      {loading ? (
        <div className="space-y-3">
          {[1, 2, 3].map((i) => (
            <div key={i} className="h-20 animate-pulse rounded-2xl bg-white border border-slate-200" />
          ))}
        </div>
      ) : conversations.length === 0 ? (
        <div className="rounded-2xl bg-white border border-slate-200 p-12 text-center">
          <MessageSquareText className="mx-auto h-10 w-10 text-slate-300" />
          <h3 className="mt-3 text-base font-semibold text-slate-900">{t.conversations.emptyTitle}</h3>
          <p className="mt-1 text-sm text-slate-500">{t.conversations.emptySubtitle}</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-3">
          {conversations.map((c) => {
            const aiMsgs = (c.messages || []).filter((m) => m.sender === "ai");
            const lastAi = aiMsgs[aiMsgs.length - 1];
            return (
              <div
                key={c.id}
                onClick={() => navigate(`/chat?conversation_id=${c.id}`)}
                className="flex cursor-pointer items-center justify-between rounded-2xl bg-white p-5 border border-slate-200 shadow-sm hover:border-blue-300 transition-colors"
              >
                <div className="min-w-0 pr-4 space-y-1.5">
                  <div className="flex items-center gap-2">
                    <h3 className="text-sm font-semibold text-slate-900 truncate">{c.title}</h3>
                    <span className="rounded-full bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-700 shrink-0">
                      {c.language}
                    </span>
                  </div>
                  {lastAi?.original_text && (
                    <p className="text-xs text-slate-600 line-clamp-1">{lastAi.original_text}</p>
                  )}
                  <div className="flex items-center gap-3 text-xs text-slate-500">
                    <span className="flex items-center gap-1">
                      <Clock className="h-3.5 w-3.5" />
                      {new Date(c.updated_at).toLocaleString()}
                    </span>
                    <span>{c.messages?.length ?? 0} messages</span>
                  </div>
                </div>

                <div className="flex items-center gap-2 shrink-0">
                  <button
                    onClick={(e) => handleDelete(c.id, e)}
                    className="rounded-lg p-2 text-slate-400 hover:bg-rose-50 hover:text-rose-600"
                    aria-label="Delete conversation"
                  >
                    <Trash2 className="h-4 w-4" />
                  </button>
                  <ArrowRight className="h-4 w-4 text-slate-400" />
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
