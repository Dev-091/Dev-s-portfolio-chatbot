import type { ChatMessage } from "./types";
const SESSION_KEY = "dev-portfolio-chatbot-session"; const MESSAGES_KEY = "dev-portfolio-chatbot-messages";
export function readSession() { return typeof window === "undefined" ? null : sessionStorage.getItem(SESSION_KEY); }
export function saveSession(id: string) { sessionStorage.setItem(SESSION_KEY, id); }
export function readMessages(): ChatMessage[] { if (typeof window === "undefined") return []; try { return JSON.parse(sessionStorage.getItem(MESSAGES_KEY) || "[]"); } catch { return []; } }
export function saveMessages(messages: ChatMessage[]) { sessionStorage.setItem(MESSAGES_KEY, JSON.stringify(messages)); }
export function clearSession() { sessionStorage.removeItem(SESSION_KEY); sessionStorage.removeItem(MESSAGES_KEY); }
