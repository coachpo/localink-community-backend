from pydantic import BaseModel

from utils import generate_timestamp


class CommunityChatMessage(BaseModel):
    sender_id: str
    content: str
    timestamp: int = generate_timestamp()
