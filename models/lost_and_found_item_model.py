from pydantic import BaseModel
from utils import generate_timestamp, generate_uid


class LostAndFoundItem(BaseModel):
    item_id: str = generate_uid()
    posted_by: str
    title: str
    description: str
    location_id: str
    posted_at: int = generate_timestamp()
