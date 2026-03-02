from fastapi import Depends, HTTPException, status, Header
from typing import Optional
from app.services.auth import decode_token

# Extract JWT from "Authorization: Bearer <token>"
def bearer_token(authorization: Optional[str] = Header(None)) -> str:
    if not authorization or not authorization.lower().statswith("bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
    return authorization.split(" ", 1)[1]

def get_current_user(token: str = Depends(bearer_token)) -> str:
    username = decode_token(token)
    if not username:
        raise HTTPException(status_code=401, detail="Invalid token")
    return username
