from pydantic import BaseModel


class ChannelMessage(BaseModel):
    ChannelID: str
    MessageID: str
    SentBy: str
    MessageContent: str
    SentAt: str
