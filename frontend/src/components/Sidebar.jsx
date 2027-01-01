import { NavLink } from "react-router-dom";
import {
  LayoutDashboard,
  MessageSquareText,
  History,
  Ticket,
  BarChart3,
  Bell,
  User,
  Settings,
  LogOut,
  Zap,
  ShieldCheck,
  X,
} from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { useLanguage } from "../context/LanguageContext";

export default function Sidebar({
  collapsed,
  mobileOpen,
  onCloseMobile,
  onLogout,
}) {
  const { user } = useAuth();
  const { language, t } = useLanguage();

  const navItems = [
    { to: "/dashboard", label: t.nav.dashboard, icon: LayoutDashboard },
    { to: "/chat", label: t.nav.chat, icon: MessageSquareText },
    { to: "/conversations", label: t.nav.conversations, icon: History },
    { to: "/tickets", label: t.nav.tickets, icon: Ticket },
    { to: "/analytics", label: t.nav.analytics, icon: BarChart3 },
    { to: "/notifications", label: t.nav.notifications, icon: Bell },
    { to: "/profile", label: t.nav.profile, icon: User },
    { to: "/settings", label: t.nav.settings, icon: Settings },
  ];

  const renderContent = (isCollapsed) => (
    <div className="flex h-full flex-col bg-white border-e border-slate-200">
      {/* Brand */}
      <div
        className={`flex items-center ${
          isCollapsed ? "justify-center px-3" : "gap-3 px-5"
        } py-4 border-b border-slate-100`}
      >
        <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-blue-600 text-white shadow-xs">
          <Zap className="h-5 w-5" />
        </div>
        {!isCollapsed && (
          <div className="min-w-0">
            <h1 className="text-sm font-bold text-slate-900 tracking-tight truncate">
              {t.appTitle}
            </h1>
            <p className="text-[11px] font-medium text-slate-500 truncate">
              Intelligent EV Support
            </p>
          </div>
        )}
      </div>

      {/* Navigation */}
      <nav className="flex-1 space-y-1 px-3 py-4 overflow-y-auto" aria-label="Main navigation">
        {navItems.map(({ to, label, icon: Icon }) => (
          <NavLink
            key={to}
            to={to}
            title={isCollapsed ? label : undefined}
            onClick={onCloseMobile}
            className={({ isActive }) =>
              `group relative flex items-center ${
                isCollapsed ? "justify-center px-2" : "gap-3 px-3"
              } rounded-xl py-2.5 text-sm font-medium transition-colors focus:outline-none focus:ring-2 focus:ring-blue-100 ${
                isActive
                  ? "bg-blue-50 text-blue-600 font-semibold"
                  : "text-slate-600 hover:bg-slate-50 hover:text-slate-900"
              }`
            }
          >
            <Icon className="h-4 w-4 shrink-0" />
            {!isCollapsed && <span className="truncate">{label}</span>}
          </NavLink>
        ))}

        {user?.role === "admin" && (
          <NavLink
            to="/admin"
            title={isCollapsed ? t.nav.admin : undefined}
            onClick={onCloseMobile}
            className={({ isActive }) =>
              `flex items-center ${
                isCollapsed ? "justify-center px-2" : "gap-3 px-3"
              } rounded-xl py-2.5 text-sm font-medium transition-colors focus:outline-none focus:ring-2 focus:ring-blue-100 ${
                isActive
                  ? "bg-blue-50 text-blue-600 font-semibold"
                  : "text-slate-600 hover:bg-slate-50 hover:text-slate-900"
              }`
            }
          >
            <ShieldCheck className="h-4 w-4 shrink-0" />
            {!isCollapsed && <span className="truncate">{t.nav.admin}</span>}
          </NavLink>
        )}
      </nav>

      {/* Bottom User Profile & Logout */}
      <div className="border-t border-slate-100 p-3 space-y-2">
        {!isCollapsed &&
          (user ? (
            <div className="rounded-xl bg-slate-50 px-3 py-2.5 border border-slate-200/70">
              <p className="text-xs font-semibold text-slate-900 truncate">{user.full_name}</p>
              <p className="text-[11px] text-slate-500 truncate">
                {user.role === "admin" ? "Administrator" : "EV Customer"} · {language}
              </p>
            </div>
          ) : (
            <div className="rounded-xl bg-slate-50 px-3 py-2.5 border border-slate-200/70">
              <p className="text-xs font-medium text-slate-700">Guest Session</p>
              <NavLink
                to="/login"
                onClick={onCloseMobile}
                className="text-[11px] font-semibold text-blue-600 hover:underline"
              >
                Sign in for full history →
              </NavLink>
            </div>
          ))}

        <button
          type="button"
          onClick={onLogout}
          title={isCollapsed ? t.nav.logout : undefined}
          className={`flex w-full items-center ${
            isCollapsed ? "justify-center px-2" : "gap-3 px-3"
          } rounded-xl py-2 text-sm font-medium text-rose-600 hover:bg-rose-50 focus:outline-none focus:ring-2 focus:ring-rose-100 transition-colors`}
        >
          <LogOut className="h-4 w-4 shrink-0" />
          {!isCollapsed && <span>{t.nav.logout}</span>}
        </button>
      </div>
    </div>
  );

  return (
    <>
      <aside
        className={`hidden lg:block shrink-0 transition-all duration-200 ${
          collapsed ? "w-16" : "w-60"
        }`}
      >
        {renderContent(collapsed)}
      </aside>

      {mobileOpen && (
        <div className="fixed inset-0 z-40 flex lg:hidden">
          <div
            className="fixed inset-0 bg-slate-900/40 backdrop-blur-xs"
            onClick={onCloseMobile}
          />
          <div className="relative z-50 w-64 max-w-xs h-full">
            <button
              type="button"
              onClick={onCloseMobile}
              className="absolute end-3 top-3.5 rounded-lg p-1.5 text-slate-500 hover:bg-slate-100"
              aria-label="Close navigation"
            >
              <X className="h-5 w-5" />
            </button>
            {renderContent(false)}
          </div>
        </div>
      )}
    </>
  );
}
