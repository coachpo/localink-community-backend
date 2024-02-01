from pydantic import BaseModel


class BusinessAd(BaseModel):
    ad_id: str
    user_id: str
    content: str
    target_location: str
    created_at: str
