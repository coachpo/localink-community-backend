import uuid
from datetime import datetime
from .firebase_utils import db, auth, storage
from .image_upload import image_upload


def generate_uid():
    return str(uuid.uuid4())


def generate_timestamp():
    current_datetime = datetime.now()
    return int(current_datetime.timestamp())
