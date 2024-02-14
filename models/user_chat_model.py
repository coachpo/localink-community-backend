from pydantic import BaseModel


class UserChat(BaseModel):
    chat_id: str
    joined_at: int
    status: str
    owner: bool = False
