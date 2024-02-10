from flask_restful import Resource, reqparse

from controllers import AuthController


class SignUpResource(Resource):
    def post(self):
        # Sign up a new user
        parser = reqparse.RequestParser()
        parser.add_argument(
            "user_type", type=int, required=True, choices=[1, 2],
            help='user_type is required. Use 1 for INDIVIDUAL, 2 for BUSINESS'
        )
        parser.add_argument(
            "email", type=str, required=True, help="Email address is required"
        )
        parser.add_argument(
            "password", type=str, required=True, help="Password is required"
        )
        parser.add_argument(
            "full_name", type=str, required=True, help="Full name is required"
        )

        args = parser.parse_args()

        # Call AuthController method to handle user registration
        response, status_code = AuthController.register_email_password(args)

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

        # Call AuthController method to handle user login
        response = AuthController.login_email_password(args)

        return response
