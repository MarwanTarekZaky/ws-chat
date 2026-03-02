from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AssyncSession
from contextlib import asynccontextmanager
from app.core.config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=False, future=True)
AsyncSessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False, class_=AssyncSession)

@asynccontextmanager
async def get_session():
    async with AssyncSession() as session:
        yield session



