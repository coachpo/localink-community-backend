from flask_restful import Api
from .auth_routes import SignUpResource, LoginResource
from .marketplace_routes import MarketplaceItemsResource

api = Api()

api.add_resource(SignUpResource, "/users/signup")
api.add_resource(LoginResource, "/users/login")
api.add_resource(
    MarketplaceItemsResource,
    "/items",
    "/items/<string:item_id>",
)


def initialize_routes(app, url_prefix=None):
    if url_prefix:
        api.prefix = url_prefix

    api.init_app(app)
