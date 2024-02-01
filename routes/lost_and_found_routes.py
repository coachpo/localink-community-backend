from flask_restful import Resource, reqparse
from middlewares import is_logged_in
from controllers import LostAndFoundController


class LostAndFoundResource(Resource):
    method_decorators = [is_logged_in]

    def get(self, item_id=None):
        if item_id:
            return LostAndFoundController.get_marketplace_item_details(item_id)
        else:
            return LostAndFoundController.get_marketplace_items()

    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument("title", type=str, required=True, help="Title is required")
        parser.add_argument(
            "description", type=str, required=True, help="Description is required"
        )
        parser.add_argument(
            "location_id", type=str, required=True, help="Location ID is required"
        )
        parser.add_argument(
            "image", type=str, required=True, help="Image is required"
        )
        
        args = parser.parse_args()

        response, status_code = LostAndFoundController.post_marketplace_item(args)

        return response, status_code
