import pyrebase
from config import firebase_config

firebase = pyrebase.initialize_app(firebase_config)

db = firebase.database()

auth = firebase.auth()

storage = firebase.storage()