import { AlertCircle } from "lucide-react";
import { PriorityBadge, SentimentBadge } from "./Badges";
import { useLanguage } from "../context/LanguageContext";

export default function PredictionPanel({
  category,
  priority,
  sentiment,
  language,
  confidence,
  needsClarification,
}) {
  const { t } = useLanguage();
  if (!category) return null;

  const pct = typeof confidence === "number" ? `${(confidence * 100).toFixed(1)}%` : "—";

  return (
    <div className="rounded-xl border border-slate-200 bg-white p-3 text-xs space-y-2 shadow-2xs">
      <div className="flex flex-wrap items-center gap-2">
        <div className="flex items-center gap-1.5">
          <span className="text-slate-500">Category:</span>
          <span className="font-semibold text-blue-700 bg-blue-50 border border-blue-100 px-2 py-0.5 rounded-md">
            {category}
          </span>
        </div>

        {priority && (
          <div className="flex items-center gap-1.5">
            <span className="text-slate-500">Priority:</span>
            <PriorityBadge priority={priority} />
          </div>
        )}

        {sentiment && (
          <div className="flex items-center gap-1.5">
            <span className="text-slate-500">Sentiment:</span>
            <SentimentBadge sentiment={sentiment} />
          </div>
        )}

        {language && (
          <div className="flex items-center gap-1.5">
            <span className="text-slate-500">{t.chat.langLabel}:</span>
            <span className="font-semibold text-slate-800">{language}</span>
          </div>
        )}

        {typeof confidence === "number" && (
          <div className="flex items-center gap-1.5">
            <span className="text-slate-500">{t.chat.confidenceLabel}:</span>
            <span className="font-semibold text-slate-900">{pct}</span>
          </div>
        )}
      </div>

      {needsClarification && (
        <div className="flex items-center gap-2 rounded-lg bg-amber-50 border border-amber-200 px-2.5 py-1.5 text-[11px] text-amber-800">
          <AlertCircle className="h-3.5 w-3.5 shrink-0 text-amber-600" />
          <span>
            Model confidence is uncertain for this input. Please share more EV-specific details for a precise classification.
          </span>
        </div>
      )}
    </div>
  );
}
