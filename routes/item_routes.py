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
        parser = reqparse.RequestParser()
        parser.add_argument("title", type=str, required=True, help="Title is required")
        parser.add_argument("item_type", type=int, required=True, help="Item type is required")
        parser.add_argument("description", type=str, required=True, help="Description is required")
        parser.add_argument("location", type=dict, required=True, help="Location is required")
        parser.add_argument('price', type=int, required=False)
        parser.add_argument('images', type=str, action='append', required=True, help='An image is required')
        args = parser.parse_args()

        response, status_code = ItemController.post_item(args)

        return response, status_code
