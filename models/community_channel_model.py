from typing import List

from pydantic import BaseModel

from utils import generate_timestamp


class CommunityChannel(BaseModel):
    title: str
    description: str
    picture: str = ""
    members: List[str] = []
    created_by: str
    created_at: int = generate_timestamp()
    geohash: str
    status: bool = False
