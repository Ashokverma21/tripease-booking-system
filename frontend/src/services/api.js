import axios from "axios";

const BASE_URL = "http://127.0.0.1:8000/api/";

// 🔓 Public API (NO TOKEN)
export const API = axios.create({
  baseURL: BASE_URL,
});

// 🔐 Protected API (WITH TOKEN)
export const authAPI = axios.create({
  baseURL: BASE_URL,
});

authAPI.interceptors.request.use((config) => {
  const token = localStorage.getItem("access");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});
