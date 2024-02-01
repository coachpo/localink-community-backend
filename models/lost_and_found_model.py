from pydantic import BaseModel
from enum import Enum
from utils import generate_timestamp, generate_uid

class LostAndFound(BaseModel):
    item_id: str = generate_uid()
    posted_by: str
    title: str
    description: str
    location_id: str
    image: str
    posted_at: int = generate_timestamp()