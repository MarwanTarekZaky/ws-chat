import { useEffect, useRef, useState } from "react";
import { connectWS } from "../ws";

export default function Chat() {
  const [messages, setMessages] = useState<string[]>([]);
  const [input, setInput] = useState("");
  const wsRef = useRef<WebSocket | null>(null);

  useEffect(() => {
    const ws = connectWS("general");
    wsRef.current = ws;

    ws.onmessage = (evt) => setMessages((m) => [...m, evt.data]);
    ws.onopen = () => setMessages((m) => [...m, "🟢 Connected"]);
    ws.onclose = () => setMessages((m) => [...m, "🔴 Disconnected"]);

    return () => ws.close();
  }, []);

  const send = () => {
    if (!input.trim()) return;
    wsRef.current?.send(input.trim());
    setInput("");
  };

  return (
    <div style={{ maxWidth: 600, margin: "20px auto" }}>
      <h2>Chat (general)</h2>
      <div style={{ border:"1px solid #ddd", height: 300, overflow: "auto", padding: 8 }}>
        {messages.map((m, i) => (<div key={i}>{m}</div>))}
      </div>
      <div style={{ marginTop: 8 }}>
        <input style={{ width: "80%" }} value={input} onChange={e=>setInput(e.target.value)} onKeyDown={(e)=>e.key==="Enter" && send()} />
        <button onClick={send}>Send</button>
      </div>
    </div>
  );
}