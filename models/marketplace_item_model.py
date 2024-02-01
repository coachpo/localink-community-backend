from pydantic import BaseModel
from typing import List

from utils import generate_timestamp, generate_uid


class MarketplaceItem(BaseModel):
    item_id: str = generate_uid()
    user_id: str
    title: str
    description: str
    price: float
    location_id: str
    images: List[str] = []
    created_at: int = generate_timestamp()
