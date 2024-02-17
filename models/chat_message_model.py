from pydantic import BaseModel

from utils import generate_timestamp


class ChatMessage(BaseModel):
    message_id: str
    chat_id: str
    sender_id: str
    text: str
    timestamp: int = generate_timestamp()
