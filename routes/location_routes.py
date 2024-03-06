from flask_restful import Resource, reqparse

from controllers.location_controller import LocationController
from middlewares import login_required


class LocationResource(Resource):
    method_decorators = [login_required]

    def put(self):
        parser = reqparse.RequestParser()
        parser.add_argument("latitude", type=float, required=True, help="Latitude is required")
        parser.add_argument("longitude", type=float, required=True, help="Longitude is required")
        parser.add_argument("address", type=str, required=False, help="Address is optional")
        parser.add_argument("zip_code", type=str, required=False, help="ZIP Code is optional")
        parser.add_argument("city", type=str, required=False, help="City  is optional")
        parser.add_argument("country", type=str, required=False, help="Country  is optional")

        args = parser.parse_args()

        response, status_code = LocationController.update_user_location(args)

        return response, status_code
