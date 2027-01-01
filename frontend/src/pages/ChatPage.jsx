import { useEffect, useState } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { Plus, Trash2, Ticket, Bot } from "lucide-react";
import { chatAPI, ticketsAPI } from "../services/api";
import { useAuth } from "../context/AuthContext";
import { useLanguage } from "../context/LanguageContext";
import { useToast } from "../context/ToastContext";
import ChatWindow from "../components/ChatWindow";
import MessageComposer from "../components/MessageComposer";

export default function ChatPage() {
  const { user } = useAuth();
  const { language, setLanguage, t } = useLanguage();
  const { addToast } = useToast();
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();

  const [conversationId, setConversationId] = useState(null);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [sending, setSending] = useState(false);
  const [error, setError] = useState("");
  const [creatingTicket, setCreatingTicket] = useState(false);
  const [lastPrediction, setLastPrediction] = useState(null);
  const [confirmClear, setConfirmClear] = useState(false);

  useEffect(() => {
    const cid = searchParams.get("conversation_id");
    if (cid) {
      chatAPI
        .getConversation(cid)
        .then((conv) => {
          setConversationId(conv.id);
          if (conv.language) setLanguage(conv.language);
          const mapped = conv.messages.map((m) => ({
            id: m.id,
            sender: m.sender,
            text: m.original_text,
            language: m.language,
            timestamp: m.created_at,
            category: m.predicted_category,
            priority: m.predicted_priority,
            sentiment: m.predicted_sentiment,
            confidence: m.overall_confidence,
          }));
          setMessages(mapped);
        })
        .catch(() => addToast("Could not load conversation.", "error"));
    }
  }, [searchParams]);

  const handleNewConversation = () => {
    setConversationId(null);
    setMessages([]);
    setLastPrediction(null);
    setInput("");
    setError("");
    setConfirmClear(false);
  };

  const handleSend = async (overrideText) => {
    const textToSend = (overrideText ?? input).trim();
    if (!textToSend || sending) return;

    setError("");
    const nowIso = new Date().toISOString();
    const tempUserMsg = {
      id: Date.now(),
      sender: "customer",
      text: textToSend,
      language,
      timestamp: nowIso,
    };
    setMessages((prev) => [...prev, tempUserMsg]);
    if (!overrideText) setInput("");
    setSending(true);

    try {
      const res = await chatAPI.sendMessage({
        message: textToSend,
        preferred_language: language,
        conversation_id: conversationId,
      });

      setConversationId(res.conversation_id);
      setLastPrediction(res);

      setMessages((prev) => [
        ...prev.slice(0, -1),
        {
          ...tempUserMsg,
          id: res.message_id,
          language: res.detected_language,
        },
        {
          id: res.message_id + 0.5,
          sender: "ai",
          text: res.ai_response,
          language: res.response_language,
          timestamp: new Date().toISOString(),
          category: res.predicted_category,
          priority: res.predicted_priority,
          sentiment: res.sentiment,
          confidence: res.confidence?.overall,
          needsClarification: res.needs_clarification,
        },
      ]);
    } catch (err) {
      const msg = err.response?.data?.detail || "Failed to reach EV Smart AI backend.";
      setError(msg);
      addToast(msg, "error");
    } finally {
      setSending(false);
    }
  };

  const handleRegenerateLast = () => {
    const customerMsgs = messages.filter((m) => m.sender === "customer");
    const lastCustomer = customerMsgs[customerMsgs.length - 1];
    if (lastCustomer && !sending) {
      handleSend(lastCustomer.text);
    }
  };

  const handleCreateTicket = async () => {
    if (!lastPrediction || creatingTicket) return;
    if (!user) {
      addToast("Please sign in to create and track support tickets.", "info");
      navigate("/login");
      return;
    }
    setCreatingTicket(true);
    try {
      const ticket = await ticketsAPI.create({
        subject: lastPrediction.original_message.slice(0, 120),
        description: lastPrediction.original_message,
        category: lastPrediction.predicted_category,
        priority: lastPrediction.predicted_priority,
        sentiment: lastPrediction.sentiment,
        language: lastPrediction.detected_language,
        confidence: lastPrediction.confidence?.overall ?? 0.0,
        conversation_id: conversationId,
      });
      addToast(`Ticket ${ticket.ticket_code} created!`, "success");
      navigate(`/tickets/${ticket.id}`);
    } catch (err) {
      addToast(err.response?.data?.detail || "Failed to create support ticket.", "error");
    } finally {
      setCreatingTicket(false);
    }
  };

  return (
    <div className="flex h-[calc(100vh-7.5rem)] flex-col rounded-2xl bg-white border border-slate-200 shadow-xs overflow-hidden">
      {/* Compact Chat Action Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-200 px-5 py-3 bg-slate-50/60">
        <div className="flex items-center gap-2.5">
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-blue-600 text-white">
            <Bot className="h-4 w-4" />
          </div>
          <div>
            <h3 className="text-sm font-bold text-slate-900">{t.chat.title}</h3>
            <p className="text-[11px] text-slate-500">{t.chat.subtitle}</p>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <button
            type="button"
            onClick={handleNewConversation}
            className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 focus:outline-none focus:ring-2 focus:ring-blue-100"
          >
            <Plus className="h-3.5 w-3.5" /> {t.chat.newChat}
          </button>

          {messages.length > 0 && (
            <button
              type="button"
              onClick={() => setConfirmClear(true)}
              className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-600 hover:text-rose-600 focus:outline-none focus:ring-2 focus:ring-rose-100"
            >
              <Trash2 className="h-3.5 w-3.5" /> {t.chat.clear}
            </button>
          )}

          {lastPrediction?.ticket_recommendation && (
            <button
              type="button"
              onClick={handleCreateTicket}
              disabled={creatingTicket}
              className="inline-flex items-center gap-1.5 rounded-lg bg-blue-600 px-3.5 py-1.5 text-xs font-semibold text-white hover:bg-blue-700 disabled:opacity-60 focus:outline-none focus:ring-2 focus:ring-blue-200"
            >
              <Ticket className="h-3.5 w-3.5" />
              {creatingTicket ? t.chat.creating : t.chat.createTicket}
            </button>
          )}
        </div>
      </div>

      <ChatWindow
        messages={messages}
        sending={sending}
        error={error}
        onSelectSuggestion={(prompt) => handleSend(prompt)}
        onRegenerateLast={handleRegenerateLast}
      />

      {lastPrediction?.requires_confirmation && !sending && (
        <div className="flex flex-wrap items-center justify-between gap-2 border-t border-blue-100 bg-blue-50/70 px-5 py-2.5 text-xs">
          <span className="font-medium text-blue-900">
            Would you like to create a support ticket for this issue?
          </span>
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={handleCreateTicket}
              disabled={creatingTicket}
              className="rounded-lg bg-blue-600 px-3 py-1 font-semibold text-white hover:bg-blue-700 disabled:opacity-60"
            >
              {creatingTicket ? t.chat.creating : "Confirm & Create Ticket"}
            </button>
            <button
              type="button"
              onClick={() => handleSend("No, not now")}
              className="rounded-lg border border-slate-200 bg-white px-3 py-1 font-semibold text-slate-600 hover:bg-slate-50"
            >
              Not now
            </button>
          </div>
        </div>
      )}

      <MessageComposer
        value={input}
        onChange={setInput}
        onSend={handleSend}
        sending={sending}
        onAttachText={(txt) => setInput(txt)}
      />

      {/* Confirmation Dialog for Clearing Chat */}
      {confirmClear && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/40 p-4">
          <div className="w-full max-w-sm rounded-2xl bg-white p-6 shadow-xl border border-slate-200 space-y-4">
            <h3 className="text-base font-bold text-slate-900">Clear conversation?</h3>
            <p className="text-xs text-slate-500">
              This will start a fresh chat window. Saved conversations remain available in My Conversations.
            </p>
            <div className="flex justify-end gap-2">
              <button
                type="button"
                onClick={() => setConfirmClear(false)}
                className="rounded-lg border border-slate-200 px-3.5 py-1.5 text-xs font-semibold text-slate-600 hover:bg-slate-50"
              >
                Cancel
              </button>
              <button
                type="button"
                onClick={handleNewConversation}
                className="rounded-lg bg-rose-600 px-3.5 py-1.5 text-xs font-semibold text-white hover:bg-rose-700"
              >
                Clear Chat
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
