from pydantic import BaseModel
from typing import List


class CommunityChannel(BaseModel):
    ChannelID: str
    ChannelName: str
    Description: str
    LocationID: str
    CreatedBy: str
    CreatedAt: str
    Members: List[str]
