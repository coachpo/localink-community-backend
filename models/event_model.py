from pydantic import BaseModel


class Event(BaseModel):
    EventID: str
    Name: str
    Description: str
    LocationID: str
    Date: str
    CreatedBy: str
    CreatedAt: str
