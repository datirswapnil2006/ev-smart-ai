import { Globe } from "lucide-react";
import { SUPPORTED_LANGUAGES } from "../services/api";
import { useLanguage } from "../context/LanguageContext";

const NATIVE_LABELS = {
  English: "English",
  Hindi: "हिन्दी (Hindi)",
  Marathi: "मराठी (Marathi)",
  Bengali: "বাংলা (Bengali)",
  Tamil: "தமிழ் (Tamil)",
  Telugu: "తెలుగు (Telugu)",
  Kannada: "ಕನ್ನಡ (Kannada)",
  Malayalam: "മലയാളം (Malayalam)",
  Gujarati: "ગુજરાતી (Gujarati)",
  Punjabi: "ਪੰਜਾਬੀ (Punjabi)",
  Turkish: "Türkçe (Turkish)",
  Persian: "فارسی (Persian)",
};

export default function LanguageSelector({ compact = false }) {
  const { language, setLanguage } = useLanguage();

  return (
    <div
      className={`inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-slate-50/80 hover:border-blue-300 focus-within:border-blue-500 focus-within:ring-2 focus-within:ring-blue-100 transition-colors ${
        compact ? "px-2.5 py-1" : "px-3 py-1.5"
      }`}
    >
      <Globe className="h-4 w-4 text-blue-600 shrink-0" />
      <select
        value={language}
        onChange={(e) => setLanguage(e.target.value)}
        className="text-xs font-semibold text-slate-700 bg-transparent focus:outline-none cursor-pointer"
        aria-label="Select language"
      >
        {SUPPORTED_LANGUAGES.map((lang) => (
          <option key={lang} value={lang}>
            {NATIVE_LABELS[lang] || lang}
          </option>
        ))}
      </select>
    </div>
  );
}
