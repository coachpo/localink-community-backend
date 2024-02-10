from pydantic import BaseModel


class Event(BaseModel):
    event_id: str
    name: str
    description: str
    date: str
    created_by: str
    created_at: int
