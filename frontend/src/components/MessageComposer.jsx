import { useRef } from "react";
import { Send, Paperclip, Globe, Loader2 } from "lucide-react";
import { useLanguage } from "../context/LanguageContext";

export default function MessageComposer({
  value,
  onChange,
  onSend,
  sending,
  onAttachText,
}) {
  const { language, isRTL, t } = useLanguage();
  const fileInputRef = useRef(null);

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      if (value.trim() && !sending) {
        onSend();
      }
    }
  };

  const handleFileChange = (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    if (file.type.startsWith("text/") || file.name.endsWith(".log") || file.name.endsWith(".csv")) {
      const reader = new FileReader();
      reader.onload = () => {
        const snippet = String(reader.result || "").slice(0, 600).trim();
        onAttachText(snippet ? `${value ? value + "\n" : ""}[${file.name}]: ${snippet}` : file.name);
      };
      reader.readAsText(file);
    } else {
      onAttachText(`${value ? value + " " : ""}[Attached: ${file.name}]`);
    }
    e.target.value = "";
  };

  return (
    <div className="border-t border-slate-200 bg-white px-4 py-3.5 sm:px-6">
      <div className="mx-auto max-w-3xl">
        <div className="rounded-2xl border border-slate-200 bg-slate-50/70 p-2 shadow-2xs focus-within:border-blue-500 focus-within:bg-white focus-within:ring-2 focus-within:ring-blue-100 transition-all">
          <textarea
            rows={2}
            dir={isRTL ? "rtl" : "ltr"}
            value={value}
            onChange={(e) => onChange(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder={t.chat.placeholder}
            className="w-full resize-none bg-transparent px-2.5 py-1.5 text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none"
          />

          <div className="flex items-center justify-between gap-2 pt-1.5 border-t border-slate-200/60 px-1">
            <div className="flex items-center gap-2">
              <input
                ref={fileInputRef}
                type="file"
                accept=".txt,.log,.csv,image/*"
                onChange={handleFileChange}
                className="hidden"
              />
              <button
                type="button"
                onClick={() => fileInputRef.current?.click()}
                className="inline-flex items-center gap-1.5 rounded-lg px-2.5 py-1 text-xs font-medium text-slate-600 hover:bg-slate-200/60 hover:text-slate-900 transition-colors"
                title="Attach diagnostic log or file"
              >
                <Paperclip className="h-3.5 w-3.5" />
                <span className="hidden sm:inline">Attach</span>
              </button>

              <span className="inline-flex items-center gap-1 rounded-md bg-blue-50 px-2 py-0.5 text-[11px] font-semibold text-blue-700">
                <Globe className="h-3 w-3" />
                {language}
              </span>
            </div>

            <div className="flex items-center gap-2">
              <span className="hidden md:inline text-[11px] text-slate-400">
                Enter to send · Shift+Enter for new line
              </span>
              <button
                type="button"
                onClick={() => onSend()}
                disabled={sending || !value.trim()}
                className="inline-flex h-9 w-9 items-center justify-center rounded-xl bg-blue-600 text-white shadow-xs hover:bg-blue-700 disabled:bg-slate-300 disabled:cursor-not-allowed focus:outline-none focus:ring-2 focus:ring-blue-200 transition-colors"
                aria-label="Send message"
              >
                {sending ? <Loader2 className="h-4 w-4 animate-spin" /> : <Send className="h-4 w-4" />}
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
