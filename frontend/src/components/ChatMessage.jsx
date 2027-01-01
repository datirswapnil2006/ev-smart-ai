import { useState } from "react";
import { Bot, User as UserIcon, Copy, Check, RotateCcw } from "lucide-react";
import PredictionPanel from "./PredictionPanel";

export default function ChatMessage({ message, onRegenerate, isRegenerating }) {
  const [copied, setCopied] = useState(false);
  const isCustomer = message.sender === "customer";

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(message.text);
      setCopied(true);
      setTimeout(() => setCopied(false), 1800);
    } catch {
      // Clipboard API unavailable
    }
  };

  const formattedTime = message.timestamp
    ? new Date(message.timestamp).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
    : "";

  return (
    <div className={`flex gap-3 ${isCustomer ? "justify-end" : "justify-start"}`}>
      {!isCustomer && (
        <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-xl bg-blue-600 text-white mt-1 shadow-2xs">
          <Bot className="h-4 w-4" />
        </div>
      )}

      <div className={`max-w-2xl space-y-2 ${isCustomer ? "items-end text-end" : "items-start"}`}>
        <div
          className={`rounded-2xl px-4 py-3 text-sm leading-relaxed whitespace-pre-wrap ${
            isCustomer
              ? "bg-blue-600 text-white rounded-be-sm shadow-xs text-start"
              : "bg-slate-100 text-slate-800 border border-slate-200/70 rounded-bs-sm text-start"
          }`}
        >
          {message.text}
        </div>

        {/* Metadata & Actions */}
        <div
          className={`flex flex-wrap items-center gap-3 text-[11px] text-slate-400 ${
            isCustomer ? "justify-end" : "justify-start"
          }`}
        >
          {formattedTime && <span>{formattedTime}</span>}

          {!isCustomer && (
            <>
              <button
                type="button"
                onClick={handleCopy}
                className="inline-flex items-center gap-1 text-slate-500 hover:text-blue-600 transition-colors"
                title="Copy response"
              >
                {copied ? <Check className="h-3 w-3 text-emerald-600" /> : <Copy className="h-3 w-3" />}
                <span>{copied ? "Copied" : "Copy"}</span>
              </button>

              {onRegenerate && (
                <button
                  type="button"
                  onClick={onRegenerate}
                  disabled={isRegenerating}
                  className="inline-flex items-center gap-1 text-slate-500 hover:text-blue-600 disabled:opacity-50 transition-colors"
                  title="Regenerate response"
                >
                  <RotateCcw className={`h-3 w-3 ${isRegenerating ? "animate-spin" : ""}`} />
                  <span>Regenerate</span>
                </button>
              )}
            </>
          )}
        </div>

        {!isCustomer && message.category && (
          <PredictionPanel
            category={message.category}
            priority={message.priority}
            sentiment={message.sentiment}
            language={message.language}
            confidence={message.confidence}
            needsClarification={message.needsClarification}
          />
        )}
      </div>

      {isCustomer && (
        <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-xl bg-slate-200 text-slate-700 mt-1">
          <UserIcon className="h-4 w-4" />
        </div>
      )}
    </div>
  );
}
