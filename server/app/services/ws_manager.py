from typing import Dict, Set
from fastapi import WebSocket

class WSManager:
    # room -> set of websocket connections
    def __init__(self):
        self.rooms: Dict[str, Set[WebSocket]] = {}

    async def connect(self, room: str, ws: WebSocket):
        await ws.accept()
        self.rooms.setdefault(room, set()).add(ws)

    def disconnect(self, room: str, ws: WebSocket):
        conns = self.rooms.get(room, set())
        conns.discard(ws)
        if not conns:
            self.rooms.pop(room, None)
        
    async def broadcast(self, room: str, message: str):
        for ws in list(self.rooms.get(room, set())):
            try:
                await ws.send_text(message)
            except Exception:
                self.disconnect(room, ws)

manager = WSManager()
