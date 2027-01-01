import { useState } from "react";
import { SUPPORTED_LANGUAGES } from "../services/api";
import { useLanguage } from "../context/LanguageContext";
import { useToast } from "../context/ToastContext";

export default function SettingsPage() {
  const { language, setLanguage, t } = useLanguage();
  const { addToast } = useToast();
  const [defaultLang, setDefaultLang] = useState(language);
  const [autoCreateTicket, setAutoCreateTicket] = useState(
    localStorage.getItem("ev_auto_ticket") === "true"
  );

  const handleSave = (e) => {
    e.preventDefault();
    setLanguage(defaultLang);
    localStorage.setItem("ev_auto_ticket", String(autoCreateTicket));
    addToast("Preferences saved.", "success");
  };

  return (
    <div className="max-w-2xl space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-slate-900">{t.settings.title}</h2>
        <p className="text-sm text-slate-500">{t.settings.subtitle}</p>
      </div>

      <form onSubmit={handleSave} className="rounded-2xl bg-white p-6 border border-slate-200 shadow-sm space-y-5">
        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">
            {t.settings.defaultLang}
          </label>
          <select
            value={defaultLang}
            onChange={(e) => setDefaultLang(e.target.value)}
            className="w-full rounded-xl border border-slate-200 px-3 py-2.5 text-sm bg-white"
          >
            {SUPPORTED_LANGUAGES.map((l) => (
              <option key={l} value={l}>{l}</option>
            ))}
          </select>
        </div>

        <label className="flex items-center gap-3 cursor-pointer">
          <input
            type="checkbox"
            checked={autoCreateTicket}
            onChange={(e) => setAutoCreateTicket(e.target.checked)}
            className="h-4 w-4 rounded border-slate-300 text-blue-600"
          />
          <span className="text-sm text-slate-700">
            Prompt to create a support ticket automatically for High/Critical issues
          </span>
        </label>

        <button
          type="submit"
          className="rounded-xl bg-blue-600 px-5 py-2.5 text-sm font-semibold text-white hover:bg-blue-700"
        >
          Save Settings
        </button>
      </form>
    </div>
  );
}
