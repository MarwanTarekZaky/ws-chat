import asyncio
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Query, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert
from app.db.session import get_session
from app.services.auth import decode_token
from app.services.redis import redis_client
from app.services.ws_manager import manager
from app.models.message import Message

router = APIRouter()

@router.websocket("/ws")
async def ws_endpoint(
    websocket: WebSocket,
    token: str = Query(...),
    room: str = Query("general"),
    session: AsyncSession = Depends(get_session),
):
    username = decode_token(token)
    if not username:
        await websocket.close(code=4401)  # Unauthorized
        return

    await manager.connect(room, websocket)

    # Subscribe to Redis channel for this room
    pubsub = redis_client.pubsub()
    await pubsub.subscribe(f"room:{room}")

    async def redis_listener():
        async for msg in pubsub.listen():
            if msg["type"] == "message":
                await manager.broadcast(room, msg["data"])

    listener_task = asyncio.create_task(redis_listener())

    try:
        while True:
            data = await websocket.receive_text()
            # Persist message & publish
            stmt = insert(Message).values(room=room, content=data, user_id=0)  # user_id=0 for demo; map username->id if needed
            await session.execute(stmt)
            await session.commit()
            await redis_client.publish(f"room:{room}", f"{username}: {data}")
    except WebSocketDisconnect:
        pass
    finally:
        listener_task.cancel()
        try:
            await pubsub.unsubscribe(f"room:{room}")
        except Exception:
            pass
        manager.disconnect(room, websocket)