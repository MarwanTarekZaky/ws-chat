from pydantic import BaseModel

class MessageIn(BaseModel):
    room: str
    content: str

class MessageOut(BaseModel):
    id: int
    room: str
    user_id: int
    content: str
