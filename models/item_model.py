from enum import IntEnum
from typing import List

from pydantic import BaseModel

from utils import generate_timestamp, generate_uid


class ItemType(IntEnum):
    FOR_SALE = 1
    GIVEAWAY = 2
    LOST_AND_FOUND = 3

class ItemStatus(IntEnum):
    AVAILABLE = 1
    TAKEN = 2

class Item(BaseModel):
    item_type: ItemType
    status: ItemStatus = ItemStatus.AVAILABLE
    posted_by: str
    title: str
    description: str
    price: float = 0.0
    images: List[str] = []
    posted_at: int = generate_timestamp()
    channel_id: str
