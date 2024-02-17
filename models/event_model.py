from pydantic import BaseModel

from utils import generate_timestamp


class Event(BaseModel):
    name: str
    description: str
    date: str
    created_by: str
    created_at: int = generate_timestamp()
    channel_id: str
