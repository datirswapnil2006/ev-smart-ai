import { NavLink } from "react-router-dom";
import { Menu, PanelLeftClose, PanelLeftOpen } from "lucide-react";
import { useAuth } from "../context/AuthContext";
import LanguageSelector from "./LanguageSelector";
import NotificationPanel from "./NotificationPanel";

export default function Header({
  pageTitle,
  pageSubtitle,
  sidebarCollapsed,
  onToggleCollapse,
  onOpenMobile,
}) {
  const { user } = useAuth();

  return (
    <header className="sticky top-0 z-20 flex items-center justify-between gap-4 border-b border-slate-200 bg-white px-4 py-3 lg:px-6">
      {/* Left: Toggle + Page Title & Subtitle */}
      <div className="flex items-center gap-3 min-w-0">
        <button
          type="button"
          onClick={onOpenMobile}
          className="rounded-lg p-2 text-slate-600 hover:bg-slate-100 lg:hidden focus:outline-none focus:ring-2 focus:ring-blue-100"
          aria-label="Open navigation"
        >
          <Menu className="h-5 w-5" />
        </button>

        <button
          type="button"
          onClick={onToggleCollapse}
          className="hidden lg:inline-flex items-center justify-center rounded-lg border border-slate-200 bg-white p-1.5 text-slate-600 hover:bg-slate-50 hover:text-slate-900 focus:outline-none focus:ring-2 focus:ring-blue-100 transition-colors"
          aria-label={sidebarCollapsed ? "Expand sidebar" : "Collapse sidebar"}
          title={sidebarCollapsed ? "Expand sidebar" : "Collapse sidebar"}
        >
          {sidebarCollapsed ? (
            <PanelLeftOpen className="h-4 w-4" />
          ) : (
            <PanelLeftClose className="h-4 w-4" />
          )}
        </button>

        <div className="min-w-0">
          <h2 className="text-sm font-semibold text-slate-900 truncate">{pageTitle}</h2>
          <p className="text-xs text-slate-500 hidden sm:block truncate">{pageSubtitle}</p>
        </div>
      </div>

      {/* Right: Language Selector, Notifications, Profile / Sign In */}
      <div className="flex items-center gap-2.5 shrink-0">
        <LanguageSelector />
        <NotificationPanel />

        {user ? (
          <NavLink
            to="/profile"
            className="hidden sm:inline-flex items-center gap-2 rounded-lg border border-slate-200 bg-white px-2.5 py-1.5 text-xs font-semibold text-slate-700 hover:border-blue-300 focus:outline-none focus:ring-2 focus:ring-blue-100 transition-colors"
          >
            <span className="flex h-5 w-5 items-center justify-center rounded-full bg-blue-600 text-[10px] font-bold text-white">
              {user.full_name?.charAt(0)?.toUpperCase() || "U"}
            </span>
            <span className="max-w-[110px] truncate">{user.full_name}</span>
          </NavLink>
        ) : (
          <NavLink
            to="/login"
            className="inline-flex items-center rounded-lg bg-blue-600 px-3.5 py-1.5 text-xs font-semibold text-white hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-200 transition-colors"
          >
            Sign In
          </NavLink>
        )}
      </div>
    </header>
  );
}
