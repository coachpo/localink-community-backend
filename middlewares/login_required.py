from utils import auth


def login_required(func):
    def wrapper(*args, **kwargs):
        user = auth.current_user

        if user:
            # User is authenticated, proceed with the original route function
            return func(*args, **kwargs)

        else:
            # Authentication failed, return an error response
            return {"error": "Please login to continue."}, 401

    return wrapper
