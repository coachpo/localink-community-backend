from flask import g, request
from utils import db

def login_required(func):
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        if auth_header and auth_header.startswith('Bearer '):
            uid = auth_header.split(' ')[1]
            user_session = db.child('users').child(uid).child('session').get().val()

            if user_session:
                # User is authenticated, proceed with the original route function
                g.uid = uid
                return func(*args, **kwargs)
            else:
                # Authentication failed, return an error response
                return {"error": "Please login to continue."}, 401

        else:
            # Authentication failed, return an error response
            return {"error": "Authorization token missing."}, 401

    return wrapper
