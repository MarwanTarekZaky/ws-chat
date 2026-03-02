from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_session
from app.models.user import User
from app.schemas.auth import UserCreate, Token
from app.services.auth import create_access_token, hash_password, verify_password

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=Token)
async def register(payload: UserCreate, session: AsyncSession = Depends(get_session)):
    exists = await session.scalar(select(User).where(User.username == payload.username))
    if exists:
        raise HTTPException(400, "Username already taken")
    user = User(username=payload.username, hashed_password=hash_password(payload.password))
    session.add(user)
    await session.commit()
    token = create_access_token(subject=payload.username)
    return Token(access_token=token)

@router.post("/login", response_model=Token)
async def login(payload: UserCreate, session: AsyncSession = Depends(get_session)):
    user = await session.scalar(select(User).where(User.username == payload.username))
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(401, "Invalid credentials")
    token = create_access_token(subject=user.username)
    return Token(access_token=token)