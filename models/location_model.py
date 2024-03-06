from pydantic import BaseModel


class Location(BaseModel):
    city: str = "Turku"
    zip_code: str = "20540"
    country: str = "Finland"
    latitude: float = 37.7749
    longitude: float = -122.4194
    address: str = "TYS"
