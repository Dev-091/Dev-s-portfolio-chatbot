import type { JDResponse, Profile } from "./types";
const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";
async function request<T>(path: string, init?: RequestInit): Promise<T> {
  let response: Response;
  try { response = await fetch(`${API_URL}${path}`, { ...init, headers: { "Content-Type": "application/json", ...(init?.headers || {}) } }); }
  catch { throw new Error("Unable to connect to the backend. Please check that the API is running."); }
  if (!response.ok) { const body = await response.json().catch(() => null); throw new Error(typeof body?.detail === "string" ? body.detail : "The request could not be completed."); }
  return response.json() as Promise<T>;
}
export const api = {
  createSession: () => request<{ session_id: string }>("/chat/session", { method: "POST" }),
  sendChat: (session_id: string, message: string) => request<{ session_id: string; answer: string }>("/chat/", { method: "POST", body: JSON.stringify({ session_id, message }) }),
  matchJD: (session_id: string, job_description: string) => request<JDResponse>("/jd/match", { method: "POST", body: JSON.stringify({ session_id, job_description }) }),
  getProfile: () => request<Profile>("/profile/"),
};
