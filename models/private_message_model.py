from pydantic import BaseModel

from utils import generate_timestamp


class PrivateChatMessage(BaseModel):
    sender_id: str
    content: str
    timestamp: int = generate_timestamp()
