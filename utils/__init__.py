import uuid
from datetime import datetime
from .firebase_utils import db, auth, storage
from .image_upload import image_upload
from math import radians, cos, sin, asin, sqrt
from .distance_calculator import is_within_range
from .dashboard_helper import fetch_channel_details


def generate_uid():
    return str(uuid.uuid4())


def generate_timestamp():
    current_datetime = datetime.now()
    return int(current_datetime.timestamp())

def haversine_distance(lat1, lon1, lat2, lon2):
    """
    Calculate the great circle distance in kilometers between two points 
    on the earth (specified in decimal degrees)
    """
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlon = lon2 - lon1 
    dlat = lat2 - lat1 
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a)) 
    r = 6371  # Radius of Earth in kilometers
    return c * r

