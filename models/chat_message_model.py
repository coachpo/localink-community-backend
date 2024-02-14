from pydantic import BaseModel


class ChatMessage(BaseModel):
    message_id: str
    chat_id: str
    sender_id: str
    text: str
    timestamp: int
