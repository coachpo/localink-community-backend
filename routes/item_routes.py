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


    def get(self):
        return ItemController.get_items()

    def post(self):
        response, status_code = ItemController.post_item(request)

        return response, status_code
