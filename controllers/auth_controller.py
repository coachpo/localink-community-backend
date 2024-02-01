from flask import make_response, request
from utils import auth, db
from models import User


class AuthController:
    @classmethod
    def register_email_password(self, data):
        try:
            # Extract optional fields or use empty strings if not provided\
            email = data["email"]
            full_name = data["full_name"]
            location_id = data.get("location_id", "")
            profile_picture = data.get("profile_picture", "")

            user = auth.create_user_with_email_and_password(email, data["password"])

            user_data = User(
                user_id=user["localId"],
                email=email,
                full_name=full_name,
                location_id=location_id,
                profile_picture=profile_picture,
            ).model_dump()

            # Create a user profile in the Realtime Database
            db.child("users").child(user["localId"]).set(user_data)

            return (
                {
                    "message": "User registered successfully",
                    "user_id": user["localId"],
                },
                201,
            )
        except Exception as e:
            # Handle the case where the email is already registered
            if "EMAIL_EXISTS" in str(e):
                return {"error": "Email already exists!"}, 409
            else:
                # Handle other authentication errors
                return {"error": f"Authentication error: {str(e)}"}, 400

    @classmethod
    def login_email_password(self, data):
        try:
            email = data["email"]
            password = data["password"]

            user = auth.sign_in_with_email_and_password(email, password)

            # Set a cookie with the user's identifier
            response = make_response({"message": "User Logged In Successfully"})
            response.set_cookie("user_id", user["localId"], secure=True, httponly=True)
            response.status_code = 200

            return response

        except Exception as e:
            # Handle the case where the email is already registered
            if "INVALID_LOGIN_CREDENTIALS" in str(e):
                return {"error": "Email or password is invalid!"}, 409
            else:
                # Handle other authentication errors
                return {"error": f"Authentication error: {str(e)}"}, 400

    @classmethod
    def login_google(cls):
        try:
            data = request.get_json()
            id_token = data["idToken"]

            user = auth.sign_in_with_oauth_token({"idToken": id_token})

            user_data = db.child("users").child(user["localId"]).get().val()

            return (
                {"message": "Google Sign-In successful", "user": user_data},
                200,
            )
        except Exception as e:
            return {"error": str(e)}, 401
