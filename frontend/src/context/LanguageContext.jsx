import { createContext, useContext, useEffect, useState } from "react";
import { TRANSLATIONS } from "../i18n/translations";
import { SUPPORTED_LANGUAGES } from "../services/api";

const LanguageContext = createContext(null);

export function LanguageProvider({ children }) {
  const [language, setLanguageState] = useState(() => {
    const saved = localStorage.getItem("ev_default_lang");
    return SUPPORTED_LANGUAGES.includes(saved) ? saved : "English";
  });

  const isRTL = language === "Persian";

  useEffect(() => {
    document.documentElement.dir = isRTL ? "rtl" : "ltr";
  }, [isRTL]);

  const setLanguage = (lang) => {
    if (!SUPPORTED_LANGUAGES.includes(lang)) return;
    localStorage.setItem("ev_default_lang", lang);
    setLanguageState(lang);
  };

  const t = TRANSLATIONS[language] || TRANSLATIONS.English;

  return (
    <LanguageContext.Provider value={{ language, setLanguage, isRTL, t }}>
      {children}
    </LanguageContext.Provider>
  );
}

export function useLanguage() {
  return useContext(LanguageContext);
}
