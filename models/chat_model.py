from typing import List

from pydantic import BaseModel


class Chat(BaseModel):
    chat_id: str
    name: str
    type: str
    participant_ids: List[str]
    owner_id: str
    created_at: int
    updated_at: int
    channel_id: str
