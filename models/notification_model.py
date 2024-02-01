from pydantic import BaseModel
from utils import generate_timestamp


class Notification(BaseModel):
    UserID: str
    NotificationID: str
    Type: str
    Message: str
    created_at: int = generate_timestamp()
