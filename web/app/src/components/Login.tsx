import { useState } from "react";
import { login, register } from "../api";
import { saveToken } from "../auth";

export default function Login({ onAuthed }: { onAuthed: () => void }) {
  const [username, setUsername] = useState("zaky");
  const [password, setPassword] = useState("secret");
  const [error, setError] = useState("");

  const do = async (mode: "login"|"register") => {
    setError("");
    try {
      const fn = mode === "login" ? login : register;
      const { access_token } = await fn(username, password);
      saveToken(access_token);
      onAuthed();
    } catch (e: any) {
      setError(e.message || "Failed");
    }
  };

  return (
    <div style={{ maxWidth: 360, margin: "40px auto" }}>
      <h2>Sign in</h2>
      <input placeholder="username" value={username} onChange={e=>setUsername(e.target.value)} />
      <input type="password" placeholder="password" value={password} onChange={e=>setPassword(e.target.value)} />
      <div style={{ display:"flex", gap: 8, marginTop: 12 }}>
        <button onClick={() => do("register")}>Register</button>
        <button onClick={() => do("login")}>Login</button>
      </div>
      {error && <p style={{ color:"crimson" }}>{error}</p>}
    </div>
  );
}