# Configure Pyrebase with Firebase project credentials
import json

service_account_key_path = "config/serviceAccountKey.json"

# Read the service account key JSON file
with open(service_account_key_path, "r") as file:
    service_account_key = json.load(file)

firebase_config = {
    "apiKey": "AIzaSyDxvkOpeeKkigdT7BphhGzslDmEO2-s3X0",
    "authDomain": "localink-project.firebaseapp.com",
    "databaseURL": "https://localink-project-default-rtdb.firebaseio.com",
    "projectId": "localink-project",
    "storageBucket": "localink-project.appspot.com",
    "messagingSenderId": "1024176391443",
    "appId": "1:1024176391443:web:4bf8af69126e62a8ddc6e6",
    "measurementId": "G-V9D7D2QMTN",
    "service_account": service_account_key,
}
