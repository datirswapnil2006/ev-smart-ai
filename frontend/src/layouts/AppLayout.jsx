import { useState } from "react";
import { NavLink, Outlet, useLocation, useNavigate } from "react-router-dom";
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
  Menu,
  X,
  ShieldCheck,
  Globe,
  PanelLeftClose,
  PanelLeftOpen,
} from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { useLanguage } from "../context/LanguageContext";
import { useToast } from "../context/ToastContext";
import { SUPPORTED_LANGUAGES } from "../services/api";

export default function AppLayout() {
  const { user, logout } = useAuth();
  const { language, setLanguage, t } = useLanguage();
  const { addToast } = useToast();
  const navigate = useNavigate();
  const location = useLocation();
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false);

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

  const currentNav = navItems.find((item) => location.pathname.startsWith(item.to));
  const pageTitle =
    location.pathname.startsWith("/admin")
      ? t.nav.admin
      : currentNav?.label || t.appTitle;

  const handleLogout = () => {
    logout();
    addToast("Signed out successfully.", "info");
    navigate("/login");
  };

  const renderSidebar = (collapsed = false) => (
    <div className="flex h-full flex-col bg-white border-r border-slate-200/80 shadow-xs">
      <div
        className={`flex items-center ${
          collapsed ? "justify-center px-3" : "justify-between px-5"
        } py-4 border-b border-slate-100`}
      >
        <div className="flex items-center gap-3 min-w-0">
          <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-gradient-to-br from-blue-600 to-indigo-600 text-white shadow-sm">
            <Zap className="h-5 w-5" />
          </div>
          {!collapsed && (
            <div className="min-w-0">
              <h1 className="text-base font-bold text-slate-900 tracking-tight truncate">
                {t.appTitle}
              </h1>
            </div>
          )}
        </div>
      </div>

      <nav className="flex-1 space-y-1 px-3 py-4 overflow-y-auto">
        {navItems.map(({ to, label, icon: Icon }) => (
          <NavLink
            key={to}
            to={to}
            title={collapsed ? label : undefined}
            onClick={() => setSidebarOpen(false)}
            className={({ isActive }) =>
              `flex items-center ${
                collapsed ? "justify-center px-2" : "gap-3 px-3.5"
              } rounded-xl py-2.5 text-sm font-medium transition-all ${
                isActive
                  ? "bg-blue-50 text-blue-700 shadow-2xs ring-1 ring-blue-100"
                  : "text-slate-600 hover:bg-slate-50 hover:text-slate-900"
              }`
            }
          >
            <Icon className="h-4 w-4 shrink-0" />
            {!collapsed && <span className="truncate">{label}</span>}
          </NavLink>
        ))}
        {user?.role === "admin" && (
          <NavLink
            to="/admin"
            title={collapsed ? t.nav.admin : undefined}
            onClick={() => setSidebarOpen(false)}
            className={({ isActive }) =>
              `flex items-center ${
                collapsed ? "justify-center px-2" : "gap-3 px-3.5"
              } rounded-xl py-2.5 text-sm font-medium transition-all ${
                isActive
                  ? "bg-blue-50 text-blue-700 shadow-2xs ring-1 ring-blue-100"
                  : "text-slate-600 hover:bg-slate-50 hover:text-slate-900"
              }`
            }
          >
            <ShieldCheck className="h-4 w-4 shrink-0" />
            {!collapsed && <span className="truncate">{t.nav.admin}</span>}
          </NavLink>
        )}
      </nav>

      <div className="border-t border-slate-100 p-3">
        {!collapsed &&
          (user ? (
            <div className="mb-2.5 rounded-xl bg-slate-50 px-3 py-2.5 border border-slate-100">
              <p className="text-sm font-semibold text-slate-900 truncate">{user.full_name}</p>
              <p className="text-xs text-slate-500 truncate">
                {user.role === "admin" ? "Administrator" : "EV Customer"} · {language}
              </p>
            </div>
          ) : (
            <div className="mb-2.5 rounded-xl bg-blue-50/70 px-3 py-2.5 border border-blue-100">
              <p className="text-xs font-medium text-blue-900">Guest Session</p>
              <NavLink to="/login" className="text-xs font-semibold text-blue-600 hover:underline">
                Sign in for full history →
              </NavLink>
            </div>
          ))}
        <button
          onClick={handleLogout}
          title={collapsed ? t.nav.logout : undefined}
          className={`flex w-full items-center ${
            collapsed ? "justify-center px-2" : "gap-3 px-3.5"
          } rounded-xl py-2.5 text-sm font-medium text-rose-600 hover:bg-rose-50 transition-colors`}
        >
          <LogOut className="h-4 w-4 shrink-0" />
          {!collapsed && <span>{t.nav.logout}</span>}
        </button>
      </div>
    </div>
  );

  return (
    <div className="flex h-screen bg-slate-50 overflow-hidden">
      {/* Desktop Collapsible Sidebar */}
      <aside
        className={`hidden lg:block shrink-0 transition-all duration-200 ${
          sidebarCollapsed ? "w-20" : "w-64"
        }`}
      >
        {renderSidebar(sidebarCollapsed)}
      </aside>

      {/* Mobile Drawer Sidebar */}
      {sidebarOpen && (
        <div className="fixed inset-0 z-40 flex lg:hidden">
          <div className="fixed inset-0 bg-slate-900/40 backdrop-blur-xs" onClick={() => setSidebarOpen(false)} />
          <div className="relative z-50 w-64 max-w-xs h-full">
            <button
              onClick={() => setSidebarOpen(false)}
              className="absolute right-3 top-4 rounded-lg p-1.5 text-slate-500 hover:bg-slate-100"
              aria-label="Close navigation"
            >
              <X className="h-5 w-5" />
            </button>
            {renderSidebar(false)}
          </div>
        </div>
      )}

      {/* Main Content */}
      <div className="flex flex-1 flex-col min-w-0 overflow-hidden">
        <header className="sticky top-0 z-20 flex items-center justify-between border-b border-slate-200/80 bg-white/95 backdrop-blur-sm px-4 py-3 lg:px-8">
          <div className="flex items-center gap-3 min-w-0">
            <button
              onClick={() => setSidebarOpen(true)}
              className="rounded-xl p-2 text-slate-600 hover:bg-slate-100 lg:hidden transition-colors"
              aria-label="Open navigation"
            >
              <Menu className="h-5 w-5" />
            </button>

            <button
              onClick={() => setSidebarCollapsed((c) => !c)}
              className="hidden lg:inline-flex items-center justify-center rounded-xl border border-slate-200 bg-white p-2 text-slate-600 hover:bg-slate-50 hover:text-slate-900 transition-colors"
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
              <p className="text-xs text-slate-500 hidden md:block truncate">
                {t.headerSubtitle}
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2.5">
            <div className="flex items-center gap-1.5 rounded-xl border border-slate-200 bg-slate-50/80 px-3 py-1.5 hover:border-blue-300 transition-colors">
              <Globe className="h-4 w-4 text-blue-600" />
              <select
                value={language}
                onChange={(e) => setLanguage(e.target.value)}
                className="text-xs font-semibold text-slate-700 bg-transparent focus:outline-none cursor-pointer"
                aria-label="Global language selector"
              >
                {SUPPORTED_LANGUAGES.map((lang) => (
                  <option key={lang} value={lang}>
                    {lang}
                  </option>
                ))}
              </select>
            </div>

            <NavLink
              to="/notifications"
              className="relative rounded-xl border border-slate-200 bg-white p-2 text-slate-600 hover:bg-slate-50 hover:text-blue-600 transition-colors"
              title={t.nav.notifications}
              aria-label={t.nav.notifications}
            >
              <Bell className="h-4 w-4" />
            </NavLink>

            {user ? (
              <NavLink
                to="/profile"
                className="hidden sm:inline-flex items-center gap-2 rounded-xl border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700 hover:border-blue-300 transition-colors"
              >
                <span className="flex h-5 w-5 items-center justify-center rounded-full bg-blue-600 text-[10px] font-bold text-white">
                  {user.full_name?.charAt(0)?.toUpperCase() || "U"}
                </span>
                <span className="max-w-[110px] truncate">{user.full_name}</span>
              </NavLink>
            ) : (
              <NavLink
                to="/login"
                className="hidden sm:inline-flex items-center rounded-xl bg-blue-600 px-3.5 py-1.5 text-xs font-semibold text-white hover:bg-blue-700 transition-colors"
              >
                Sign In
              </NavLink>
            )}
          </div>
        </header>

        <main className="flex-1 overflow-y-auto p-4 lg:p-8">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
