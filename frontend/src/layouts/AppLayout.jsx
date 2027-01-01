import { useState } from "react";
import { Outlet, useLocation, useNavigate } from "react-router-dom";
import Sidebar from "../components/Sidebar";
import Header from "../components/Header";
import { useAuth } from "../context/AuthContext";
import { useLanguage } from "../context/LanguageContext";
import { useToast } from "../context/ToastContext";

export default function AppLayout() {
  const { logout } = useAuth();
  const { isRTL, t } = useLanguage();
  const { addToast } = useToast();
  const navigate = useNavigate();
  const location = useLocation();
  const [mobileOpen, setMobileOpen] = useState(false);
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false);

  const routeMeta = [
    { prefix: "/dashboard", title: t.nav.dashboard, subtitle: t.headerSubtitle },
    { prefix: "/chat", title: t.nav.chat, subtitle: t.chat.subtitle },
    { prefix: "/conversations", title: t.nav.conversations, subtitle: t.conversations.subtitle },
    { prefix: "/tickets", title: t.nav.tickets, subtitle: t.tickets.subtitle },
    { prefix: "/analytics", title: t.nav.analytics, subtitle: t.analytics.subtitle },
    { prefix: "/notifications", title: t.nav.notifications, subtitle: t.notifications.subtitle },
    { prefix: "/profile", title: t.nav.profile, subtitle: t.profile.subtitle },
    { prefix: "/settings", title: t.nav.settings, subtitle: t.settings.subtitle },
    { prefix: "/admin", title: t.nav.admin, subtitle: t.headerSubtitle },
  ];

  const currentMeta = routeMeta.find((r) => location.pathname.startsWith(r.prefix)) || {
    title: t.appTitle,
    subtitle: t.headerSubtitle,
  };

  const handleLogout = () => {
    logout();
    addToast("Signed out successfully.", "info");
    navigate("/login");
  };

  return (
    <div dir={isRTL ? "rtl" : "ltr"} className="flex h-screen bg-[#F8FAFC] text-[#1E293B] overflow-hidden">
      <Sidebar
        collapsed={sidebarCollapsed}
        mobileOpen={mobileOpen}
        onCloseMobile={() => setMobileOpen(false)}
        onLogout={handleLogout}
      />

      <div className="flex flex-1 flex-col min-w-0 overflow-hidden">
        <Header
          pageTitle={currentMeta.title}
          pageSubtitle={currentMeta.subtitle}
          sidebarCollapsed={sidebarCollapsed}
          onToggleCollapse={() => setSidebarCollapsed((c) => !c)}
          onOpenMobile={() => setMobileOpen(true)}
        />

        <main className="flex-1 overflow-y-auto p-4 lg:p-6">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
