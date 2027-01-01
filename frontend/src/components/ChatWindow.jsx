import { useEffect, useRef, useState } from "react";
import {
  BatteryCharging,
  Zap,
  CreditCard,
  Smartphone,
  Gauge,
  Wrench,
  Bot,
  Loader2,
  Sparkles,
  ArrowDown,
  AlertTriangle,
} from "lucide-react";
import SuggestionCard from "./SuggestionCard";
import ChatMessage from "./ChatMessage";
import { SUGGESTIONS_BY_LANGUAGE } from "../i18n/translations";
import { useLanguage } from "../context/LanguageContext";

const PROMPT_META = [
  {
    icon: Zap,
    title: "My EV is not charging.",
    description: "Troubleshoot wallbox, CCS2 DC fast charger, or port latch issues.",
  },
  {
    icon: BatteryCharging,
    title: "My battery drains too quickly.",
    description: "Diagnose rapid SOC drops, BMS alerts, or battery thermal warnings.",
  },
  {
    icon: CreditCard,
    title: "My charging payment failed.",
    description: "Resolve duplicate wallet debits, UPI mandates, or pending refunds.",
  },
  {
    icon: Smartphone,
    title: "My EV mobile app is not working.",
    description: "Fix login crashes, OTA update stalls, or digital key pairing.",
  },
  {
    icon: Gauge,
    title: "My vehicle suddenly lost power.",
    description: "Report limp mode, weak regen braking, or abnormal motor noise.",
  },
  {
    icon: Wrench,
    title: "I need help with vehicle servicing.",
    description: "Schedule periodic maintenance, warranty checks, or workshop support.",
  },
];

export default function ChatWindow({
  messages,
  sending,
  error,
  onSelectSuggestion,
  onRegenerateLast,
}) {
  const { language, t } = useLanguage();
  const scrollRef = useRef(null);
  const endRef = useRef(null);
  const [showScrollBtn, setShowScrollBtn] = useState(false);

  const localizedPrompts = SUGGESTIONS_BY_LANGUAGE[language] || SUGGESTIONS_BY_LANGUAGE.English;

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, sending]);

  const handleScroll = () => {
    const el = scrollRef.current;
    if (!el) return;
    const distanceFromBottom = el.scrollHeight - el.scrollTop - el.clientHeight;
    setShowScrollBtn(distanceFromBottom > 120);
  };

  const scrollToBottom = () => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  return (
    <div className="relative flex-1 overflow-y-auto px-4 py-6 sm:px-6" ref={scrollRef} onScroll={handleScroll}>
      <div className="mx-auto max-w-3xl space-y-5 pb-4">
        {messages.length === 0 ? (
          <div className="py-6 space-y-7">
            <div className="text-center space-y-2.5">
              <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-2xl bg-blue-50 text-blue-600 border border-blue-100">
                <Sparkles className="h-6 w-6" />
              </div>
              <h3 className="text-xl font-bold text-slate-900 tracking-tight">
                {t.chat.emptyTitle}
              </h3>
              <p className="mx-auto max-w-lg text-sm text-slate-500">
                {t.chat.emptySubtitle}
              </p>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              {PROMPT_META.map((meta, idx) => (
                <SuggestionCard
                  key={meta.title}
                  icon={meta.icon}
                  title={language === "English" ? meta.title : localizedPrompts[idx] || meta.title}
                  description={meta.description}
                  prompt={localizedPrompts[idx] || meta.title}
                  onSelect={onSelectSuggestion}
                />
              ))}
            </div>
          </div>
        ) : (
          messages.map((m, idx) => {
            const isLastAi =
              m.sender === "ai" &&
              idx === messages.length - 1;
            return (
              <ChatMessage
                key={m.id}
                message={m}
                onRegenerate={isLastAi ? onRegenerateLast : undefined}
                isRegenerating={sending}
              />
            );
          })
        )}

        {sending && (
          <div className="flex items-center gap-3">
            <div className="flex h-8 w-8 items-center justify-center rounded-xl bg-blue-600 text-white">
              <Bot className="h-4 w-4" />
            </div>
            <div className="flex items-center gap-2 rounded-2xl border border-slate-200 bg-slate-100 px-4 py-3 text-sm text-slate-600">
              <Loader2 className="h-4 w-4 animate-spin text-blue-600" />
              <span>{t.chat.analyzing}</span>
            </div>
          </div>
        )}

        {error && (
          <div className="flex items-center gap-2.5 rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-xs font-medium text-rose-800">
            <AlertTriangle className="h-4 w-4 shrink-0 text-rose-600" />
            <span>{error}</span>
          </div>
        )}

        <div ref={endRef} />
      </div>

      {showScrollBtn && (
        <button
          type="button"
          onClick={scrollToBottom}
          className="fixed bottom-32 end-8 z-20 flex h-9 w-9 items-center justify-center rounded-full border border-slate-200 bg-white text-slate-600 shadow-md hover:bg-slate-50 hover:text-blue-600 transition-all"
          title="Scroll to latest message"
          aria-label="Scroll to latest message"
        >
          <ArrowDown className="h-4 w-4" />
        </button>
      )}
    </div>
  );
}
