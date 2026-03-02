import { getToken } from "./auth";

export function connectWS(room = "general"): WebSocket {
  const token = getToken();
  if (!token) throw new Error("Not authenticated");

  // Nginx proxies /ws to backend ws endpoint
  const url = `${location.protocol === "https:" ? "wss" : "ws"}://${location.host}/ws?token=${encodeURIComponent(token)}&room=${encodeURIComponent(room)}`;
  return new WebSocket(url);
}