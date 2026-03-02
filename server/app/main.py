from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncEngine
from app.core.config import settings
from app.db.session import engine
from app.db.base import Base
from app.api.routes_auth import router as auth_router
from app.api.routes_health import router as health_router
from app.ws.endpoints import router as ws_router

app = FastAPI(title=settings.PROJECT_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix=settings.API_PREFIX)
app.include_router(auth_router, prefix=settings.API_PREFIX)
app.include_router(ws_router)

@app.on_event("startup")
async def on_startup():
    # Create tables automatically for local/dev
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)