from flask import request
from flask_restful import Resource, reqparse

from controllers import UserController
from middlewares import login_required


class SignUpResource(Resource):
    def post(self):
        # Sign up a new user
        response, status_code = UserController.register_email_password(request)

        return response, status_code


class LoginResource(Resource):
    def post(self):
        # Log in a user
        parser = reqparse.RequestParser()
        parser.add_argument(
            "email", type=str, required=True, help="Email address is required"
        )
        parser.add_argument(
            "password", type=str, required=True, help="Password is required"
        )

        args = parser.parse_args()

        # Call UserController method to handle user login
        response = UserController.login_email_password(args)

        return response

class GoogleLoginResource(Resource):
    def post(self):
        try:
            data = request.get_json()
            id_token = data["idToken"]

            # Authenticate user with Google OAuth token using UserController method
            response, status_code = UserController.login_google(id_token)

            return response, status_code

        except Exception as e:
            return {"error": str(e)}, 500

class DashboardResource(Resource):
    method_decorators = [login_required]

    def get(self):
        return UserController.get_dashboard()
    
class UserResource(Resource):
    method_decorators = [login_required]
    
    def get(self):
        return UserController.verify_user_session()

    def put(self):
        return UserController.update_profile_picture(request)