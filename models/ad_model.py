from datetime import datetime
from typing import List

from pydantic import BaseModel


class AdvertisementModel(BaseModel):
    id: str
    title: str
    description: str
    image_url: str
    category: str
    start_date: int
    end_date: int
    tags: List[str]
