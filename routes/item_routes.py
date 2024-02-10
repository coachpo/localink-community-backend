from flask import request
from flask_restful import Resource, reqparse

from controllers import ItemController
from middlewares import login_required


class ItemResource(Resource):
    method_decorators = [login_required]

    def get(self, item_id):
        return ItemController.get_item_details(item_id)


class ItemsResource(Resource):
    method_decorators = [login_required]

    # Define the parser as a class variable
    parser = reqparse.RequestParser()
    parser.add_argument('item_type', type=int, required=True, choices=[1, 2, 3],
                        help='item_type is required. Use 1 for MARKETPLACE, 2 for GIVEAWAY, 3 for LOST_AND_FOUND')

    def get(self):
        # Access the parser using the class variable
        args = ItemsResource.parser.parse_args()

        item_type = args.get('item_type')
        return ItemController.get_items(item_type)

    def post(self):
        response, status_code = ItemController.post_item(request)

        return response, status_code
