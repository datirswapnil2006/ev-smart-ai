import axios from "axios";

const API_BASE_URL = import.meta.env.VITE_API_URL || "";

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem("ev_token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const SUPPORTED_LANGUAGES = [
  "English",
  "Hindi",
  "Marathi",
  "Bengali",
  "Tamil",
  "Telugu",
  "Kannada",
  "Malayalam",
  "Gujarati",
  "Punjabi",
  "Turkish",
  "Persian",
];

export const EV_CATEGORIES = [
  "Charging",
  "Payment or refund",
  "Account",
  "App problem",
  "Something else",
];

export const authAPI = {
  login: (data) => api.post("/api/auth/login", data).then((r) => r.data),
  register: (data) => api.post("/api/auth/register", data).then((r) => r.data),
  me: () => api.get("/api/auth/me").then((r) => r.data),
  updateMe: (data) => api.patch("/api/auth/me", data).then((r) => r.data),
  changePassword: (data) => api.post("/api/auth/change-password", data).then((r) => r.data),
};

export const chatAPI = {
  sendMessage: (data) => api.post("/api/chat", data).then((r) => r.data),
  listConversations: () => api.get("/api/conversations").then((r) => r.data),
  getConversation: (id) => api.get(`/api/conversations/${id}`).then((r) => r.data),
  deleteConversation: (id) => api.delete(`/api/conversations/${id}`),
};

export const ticketsAPI = {
  predict: (data) => api.post("/api/tickets/predict", data).then((r) => r.data),
  create: (data) => api.post("/api/tickets", data).then((r) => r.data),
  list: (params) => api.get("/api/tickets", { params }).then((r) => r.data),
  get: (id) => api.get(`/api/tickets/${id}`).then((r) => r.data),
  update: (id, data) => api.patch(`/api/tickets/${id}`, data).then((r) => r.data),
  adminUpdate: (id, data) => api.patch(`/api/tickets/${id}/admin`, data).then((r) => r.data),
};

export const analyticsAPI = {
  summary: () => api.get("/api/analytics/summary").then((r) => r.data),
  adminSummary: () => api.get("/api/analytics/admin-summary").then((r) => r.data),
  health: () => api.get("/api/health").then((r) => r.data),
};
