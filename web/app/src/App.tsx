import { useState } from "react";
import { isAuthed } from "./auth";
import Login from "./components/Login";
import Chat from "./components/Chat";

export default function App() {
  const [authed, setAuthed] = useState(isAuthed());
  return authed ? <Chat /> : <Login onAuthed={() => setAuthed(true)} />;
}