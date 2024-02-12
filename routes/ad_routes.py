from flask_restful import Resource, reqparse

from controllers import AdController
from middlewares import login_required


class AdResource(Resource):
    method_decorators = [login_required]

    def get(self, ad_id):
        return AdController.get_ad_detail(ad_id)


class AdsResource(Resource):
    method_decorators = [login_required]

    def get(self):
        return AdController.get_ads()

    def post(self):
        parser = reqparse.RequestParser()

        parser.add_argument("title", type=str, required=True, help="Title is required")
        parser.add_argument("description", type=str, required=True, help="Description is required")
        parser.add_argument("image_url", type=str, required=True, help="Image URL is required")
        parser.add_argument("category", type=str, required=True, help="Category is required")
        parser.add_argument("start_date", type=int, required=True, help="Start Date is required")
        parser.add_argument("end_date", type=int, required=True, help="End Date is required")
        parser.add_argument("tags", type=lambda x: x if isinstance(x, list) else [x], required=True,
                            help="Tags is required", location="json")
        parser.add_argument("location", type=dict, required=True, help="Location is required")

        return AdController.post_ad(parser.parse_args())
