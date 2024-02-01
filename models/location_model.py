from pydantic import BaseModel


class Location(BaseModel):
    location_id: str
    city: str
    state: str
    country: str
    latitude: float
    longitude: float
