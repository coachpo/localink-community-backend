from pydantic import BaseModel


class UserPrivateChat(BaseModel):
    chat_id: str
    create_at: int
    participants: list
