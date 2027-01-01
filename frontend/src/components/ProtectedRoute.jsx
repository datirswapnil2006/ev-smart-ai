import { useAuth } from "../context/AuthContext";
import AuthRequiredCard from "./AuthRequiredCard";

export default function ProtectedRoute({ children }) {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <div className="flex min-h-[50vh] items-center justify-center text-sm text-slate-500">
        Verifying session...
      </div>
    );
  }

  if (!user) {
    return <AuthRequiredCard />;
  }

  return children;
}
