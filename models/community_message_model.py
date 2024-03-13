from pydantic import BaseModel

from utils import generate_timestamp


class CommunityChatMessage(BaseModel):
    community_id: str
    sender_id: str
    text: str
    timestamp: int = generate_timestamp()
