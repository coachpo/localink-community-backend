from pydantic import BaseModel

from utils import generate_timestamp


class PrivateChatMessage(BaseModel):
    chat_id: str
    sender_id: str
    text: str
    timestamp: int = generate_timestamp()
