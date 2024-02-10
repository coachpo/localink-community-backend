import uuid
from datetime import datetime

import pyrebase

from config import firebase_config


def generate_uid():
    return str(uuid.uuid4())


# Get the current date and time
current_datetime = datetime.now()


def generate_timestamp():
    return int(current_datetime.timestamp())


firebase = pyrebase.initialize_app(firebase_config)

db = firebase.database()

auth = firebase.auth()
