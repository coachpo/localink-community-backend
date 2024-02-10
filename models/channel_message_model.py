from pydantic import BaseModel

from utils import generate_timestamp


class ChannelMessage(BaseModel):
    channel_id: str
    content: str
    sent_by: str
    sent_at: int = generate_timestamp()
