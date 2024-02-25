from collections import OrderedDict
from flask import make_response, request

from models import User, UserType
from utils import auth, db, image_upload, is_within_range

class UserController:
    @classmethod
    def register_email_password(self, data):
        try:
            # Access form data directly from the Flask request object
            user_type = data.form.get("user_type") or UserType.INDIVIDUAL
            first_name = data.form.get("first_name")
            last_name = data.form.get("last_name")
            email = data.form.get("email")
            password = data.form.get("password")
            profile_picture = data.files.getlist("profile_picture") 

            # Perform validation checks
            if not (first_name and last_name and email and password):
                return {"error": "Missing required fields"}, 400
            
            # Create a user in the Firebase Authentication
            user = auth.create_user_with_email_and_password(email, password)
            
            # If profile picture is attached, upload it to the storage bucket
            if profile_picture:
                profile_picture = image_upload(profile_picture)[0]
            else:
                profile_picture = ""

            # Create a user document in the Realtime Database
            user_data = User(
                user_type = user_type,
                first_name = first_name,
                last_name = last_name,
                email = email,
                profile_picture = profile_picture
            ).model_dump()

            # Push the user data to the database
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

            auth.sign_in_with_email_and_password(email, password)

            # Set a cookie with the user's identifier
            response = make_response({"message": "User Logged In Successfully"})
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
    def login_google(cls, data):
        try:
            data = request.get_json()
            id_token = data["idToken"]

            # Authenticate user with Google OAuth token
            user = auth.sign_in_with_oauth_token({"idToken": id_token})

            # Check if the user already exists in the database
            user_ref = db.child("users").child(user["localId"])
            user_data = user_ref.get().val()
            
            if not user_data:
                # If the user does not exist, create a new user document
                user = User(
                    user_type=UserType.GOOGLE,
                    email=user["email"],
                    first_name=user.get("firstName", ""),
                    last_name=user.get("lastName", ""),
                    profile_picture=user.get("photoUrl", ""),
                    # Add additional user data as needed
                )
                user_ref.set(user.model_dump())

            # Return success response
            return {"message": "Google Sign-In successful", "user": user_data}, 200

        except Exception as e:
            return {"error": str(e)}, 401
        
    @classmethod
    def get_dashboard(self):
        try:
            # Dashboard logic here
            user_id = auth.current_user["localId"]

            user_joined_channels = db.child('users').child(user_id).child('joined_channels').get().val()

            channels = OrderedDict()
            items = OrderedDict()
            events = OrderedDict()

            # Filter joined community channels
            for channel_id in user_joined_channels:
                channel_details = db.child('community_channels').child(channel_id).get().val()
                channel_items = db.child('items').order_by_child('channel_id').equal_to(channel_id).get().val()
                channel_events = db.child('events').order_by_child('channel_id').equal_to(channel_id).get().val()
                items.update(channel_items)
                events.update(channel_events)
                channels[channel_id] = channel_details
            

            dashboard_data = {
                "community_channels": channels,
                "items": items,
                "events": events,
            }

            return {"dashboard_data": dashboard_data}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @classmethod
    def update_profile_picture(self, data):
        try:
            user_id = auth.current_user["localId"]
            profile_picture = data.files.getlist("profile_picture")

            # Perform validation checks
            if not profile_picture:
                return {"error": "Profile picture is required"}, 400

            # Upload the new profile picture to the storage bucket
            profile_picture = image_upload(profile_picture)[0]

            # Update the user's profile picture in the Realtime Database
            db.child("users").child(user_id).child("profile_picture").set(profile_picture)

            return {"message": "Profile picture updated successfully"}, 200
        except Exception as e:
            return {"error": str(e)}, 500