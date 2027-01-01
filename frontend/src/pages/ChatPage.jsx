import { useEffect, useRef, useState } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import {
  Send,
  Plus,
  Trash2,
  Ticket,
  Globe,
  Bot,
  User as UserIcon,
  Sparkles,
  Loader2,
} from "lucide-react";
import { chatAPI, SUPPORTED_LANGUAGES, ticketsAPI } from "../services/api";
import { SUGGESTIONS_BY_LANGUAGE } from "../i18n/translations";
import { useLanguage } from "../context/LanguageContext";
import { useToast } from "../context/ToastContext";
import { PriorityBadge, SentimentBadge } from "../components/Badges";

export default function ChatPage() {
  const { language, setLanguage, t } = useLanguage();
  const { addToast } = useToast();
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();

  const [conversationId, setConversationId] = useState(null);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [sending, setSending] = useState(false);
  const [creatingTicket, setCreatingTicket] = useState(false);
  const [lastPrediction, setLastPrediction] = useState(null);
  const endRef = useRef(null);

  useEffect(() => {
    const cid = searchParams.get("conversation_id");
    if (cid) {
      chatAPI
        .getConversation(cid)
        .then((conv) => {
          setConversationId(conv.id);
          setLanguage(conv.language || "English");
          const mapped = conv.messages.map((m) => ({
            id: m.id,
            sender: m.sender,
            text: m.original_text,
            language: m.language,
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

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, sending]);

  const handleNewConversation = () => {
    setConversationId(null);
    setMessages([]);
    setLastPrediction(null);
    setInput("");
  };

  const handleSend = async (overrideText) => {
    const textToSend = (overrideText ?? input).trim();
    if (!textToSend || sending) return;

    const tempUserMsg = {
      id: Date.now(),
      sender: "customer",
      text: textToSend,
      language,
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
          category: res.predicted_category,
          priority: res.predicted_priority,
          sentiment: res.sentiment,
          confidence: res.confidence?.overall,
        },
        {
          id: res.message_id + 0.5,
          sender: "ai",
          text: res.ai_response,
          language: res.response_language,
          category: res.predicted_category,
          priority: res.predicted_priority,
          sentiment: res.sentiment,
          confidence: res.confidence?.overall,
          confidenceDetail: res.confidence,
        },
      ]);
    } catch (err) {
      addToast(err.response?.data?.detail || "Failed to reach EV Smart AI backend.", "error");
    } finally {
      setSending(false);
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const handleCreateTicket = async () => {
    if (!lastPrediction || creatingTicket) return;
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
    <div className="flex h-[calc(100vh-8.5rem)] flex-col rounded-2xl bg-white border border-slate-200 shadow-sm overflow-hidden">
      {/* Chat Toolbar */}
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-100 px-5 py-3.5 bg-slate-50/70">
        <div className="flex items-center gap-3">
          <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-blue-600 text-white">
            <Bot className="h-5 w-5" />
          </div>
          <div>
            <h2 className="text-sm font-bold text-slate-900">{t.chat.title}</h2>
            <p className="text-xs text-slate-500">{t.chat.subtitle}</p>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <div className="flex items-center gap-1.5 rounded-xl border border-slate-200 bg-white px-3 py-1.5">
            <Globe className="h-4 w-4 text-blue-600" />
            <select
              value={language}
              onChange={(e) => setLanguage(e.target.value)}
              className="text-xs font-medium text-slate-700 bg-transparent focus:outline-none"
              aria-label="Select preferred language"
            >
              {SUPPORTED_LANGUAGES.map((lang) => (
                <option key={lang} value={lang}>
                  {lang}
                </option>
              ))}
            </select>
          </div>

          <button
            onClick={handleNewConversation}
            className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-50"
          >
            <Plus className="h-3.5 w-3.5" /> {t.chat.newChat}
          </button>

          {messages.length > 0 && (
            <button
              onClick={handleNewConversation}
              className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-600 hover:text-rose-600"
            >
              <Trash2 className="h-3.5 w-3.5" /> {t.chat.clear}
            </button>
          )}

          {lastPrediction && (
            <button
              onClick={handleCreateTicket}
              disabled={creatingTicket}
              className="inline-flex items-center gap-1.5 rounded-xl bg-blue-600 px-3.5 py-1.5 text-xs font-semibold text-white hover:bg-blue-700 disabled:opacity-60"
            >
              <Ticket className="h-3.5 w-3.5" />
              {creatingTicket ? t.chat.creating : t.chat.createTicket}
            </button>
          )}
        </div>
      </div>

      {/* Message Stream */}
      <div className="flex-1 overflow-y-auto p-5 space-y-5">
        {messages.length === 0 ? (
          <div className="mx-auto max-w-2xl py-8 text-center space-y-6">
            <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-2xl bg-blue-50 text-blue-600">
              <Sparkles className="h-7 w-7" />
            </div>
            <div>
              <h3 className="text-lg font-bold text-slate-900">{t.chat.emptyTitle}</h3>
              <p className="mt-1 text-sm text-slate-500">{t.chat.emptySubtitle}</p>
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5 text-left">
              {(SUGGESTIONS_BY_LANGUAGE[language] || SUGGESTIONS_BY_LANGUAGE.English).map((s) => (
                <button
                  key={s}
                  onClick={() => handleSend(s)}
                  className="rounded-xl border border-slate-200 bg-slate-50/60 p-3 text-xs font-medium text-slate-700 hover:border-blue-300 hover:bg-blue-50/50 transition-colors"
                >
                  {s}
                </button>
              ))}
            </div>
          </div>
        ) : (
          messages.map((m) => (
            <div
              key={m.id}
              className={`flex gap-3 ${m.sender === "customer" ? "justify-end" : "justify-start"}`}
            >
              {m.sender === "ai" && (
                <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-xl bg-blue-600 text-white mt-1">
                  <Bot className="h-4 w-4" />
                </div>
              )}

              <div className={`max-w-xl space-y-2 ${m.sender === "customer" ? "items-end" : "items-start"}`}>
                <div
                  className={`rounded-2xl px-4 py-3 text-sm leading-relaxed ${
                    m.sender === "customer"
                      ? "bg-blue-600 text-white rounded-br-sm"
                      : "bg-slate-100 text-slate-900 rounded-bl-sm"
                  }`}
                >
                  {m.text}
                </div>

                {m.sender === "ai" && m.category && (
                  <div className="flex flex-wrap items-center gap-2 rounded-xl border border-slate-200 bg-white px-3 py-2 text-xs shadow-xs">
                    <span className="font-semibold text-blue-700 bg-blue-50 px-2 py-0.5 rounded-md">
                      {m.category}
                    </span>
                    <PriorityBadge priority={m.priority} />
                    <SentimentBadge sentiment={m.sentiment} />
                    <span className="text-slate-500">
                      Lang: <strong className="text-slate-700">{m.language}</strong>
                    </span>
                    {typeof m.confidence === "number" && (
                      <span className="text-slate-500">
                        Confidence:{" "}
                        <strong className="text-slate-800">{(m.confidence * 100).toFixed(1)}%</strong>
                      </span>
                    )}
                  </div>
                )}
              </div>

              {m.sender === "customer" && (
                <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-xl bg-slate-200 text-slate-700 mt-1">
                  <UserIcon className="h-4 w-4" />
                </div>
              )}
            </div>
          ))
        )}

        {sending && (
          <div className="flex items-center gap-3">
            <div className="flex h-8 w-8 items-center justify-center rounded-xl bg-blue-600 text-white">
              <Bot className="h-4 w-4" />
            </div>
            <div className="flex items-center gap-2 rounded-2xl bg-slate-100 px-4 py-3 text-sm text-slate-600">
              <Loader2 className="h-4 w-4 animate-spin text-blue-600" />
              <span>{t.chat.analyzing}</span>
            </div>
          </div>
        )}
        <div ref={endRef} />
      </div>

      {/* Input Bar */}
      <div className="border-t border-slate-100 p-4 bg-white">
        <div className="flex items-end gap-3">
          <textarea
            rows={1}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder={t.chat.placeholder}
            className="flex-1 resize-none rounded-xl border border-slate-200 px-4 py-3 text-sm focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-100"
          />
          <button
            onClick={() => handleSend()}
            disabled={sending || !input.trim()}
            className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-blue-600 text-white hover:bg-blue-700 disabled:opacity-50 transition-colors"
            aria-label="Send message"
          >
            <Send className="h-4 w-4" />
          </button>
        </div>
      </div>
    </div>
  );
}
