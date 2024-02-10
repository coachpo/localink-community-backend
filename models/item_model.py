from enum import IntEnum
from typing import List

from pydantic import BaseModel

from utils import generate_timestamp, generate_uid


class ItemType(IntEnum):
    FOR_SALE = 1
    GIVEAWAY = 2
    LOST_AND_FOUND = 3


class Item(BaseModel):
    item_id: str = generate_uid()
    item_type: ItemType
    posted_by: str
    title: str
    description: str
    price: float = 0.0
    location_id: str
    images: List[str] = []
    posted_at: int = generate_timestamp()
